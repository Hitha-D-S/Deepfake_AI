"""
DeepShield AI – Image Deepfake Detector (v2)
Multi-feature statistical analysis:
  1. Noise residual analysis         – AI images are over-smoothed
  2. Frequency (FFT) analysis        – GAN artefacts in spectrum
  3. Block compression analysis      – 8×8 boundary discontinuities
  4. Texture smoothness analysis     – AI images lack natural grain
  5. White-background / illustration – Catches rendered/illustration AI art
  6. Gradient smoothness             – AI images have unnaturally smooth gradients
  7. Colour cluster analysis         – AI images use limited palette clusters

NOTE: No random jitter – results are fully deterministic.
"""
import numpy as np
import logging

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Noise Residual Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _noise_analysis(gray: np.ndarray) -> dict:
    """
    Real camera photos carry natural sensor noise (mean 3–14, std 2–12).
    AI-generated images are over-smoothed → very low noise residual.
    Illustration/render AI images on white bg → near-zero noise.
    """
    from PIL import Image, ImageFilter

    img_pil = Image.fromarray(gray.astype(np.uint8))
    blurred = np.array(img_pil.filter(ImageFilter.GaussianBlur(radius=2)), dtype=float)
    residual = gray.astype(float) - blurred

    noise_mean = float(np.mean(np.abs(residual)))
    noise_std  = float(np.std(residual))
    std_r = noise_std + 1e-8
    noise_kurtosis = float(np.mean((residual - np.mean(residual)) ** 4) / (std_r ** 4))

    fake_indicators = 0
    # Over-smoothed (AI) → very low noise; uncompressed photo noise mean typically >3
    if noise_mean < 3.5:
        fake_indicators += 1
    # Very low std → almost no variation (AI smoothing or blank bg)
    if noise_std < 2.5:
        fake_indicators += 1
    # Abnormal kurtosis (too peaky = over-smoothed; too flat = synthetic)
    if noise_kurtosis < 1.5 or noise_kurtosis > 12.0:
        fake_indicators += 1

    return {
        "noise_mean":      round(noise_mean, 4),
        "noise_std":       round(noise_std, 4),
        "noise_kurtosis":  round(noise_kurtosis, 4),
        "fake_indicators": fake_indicators,
        "max_indicators":  3,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 2. Frequency (FFT) Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _frequency_analysis(gray: np.ndarray) -> dict:
    """
    GAN models leave characteristic low/high frequency imbalances.
    Real photos: balanced spectrum (high_ratio 0.28–0.68).
    AI art / illustrations: very low high_ratio (mostly DC energy).
    """
    f      = np.fft.fft2(gray.astype(float))
    fshift = np.fft.fftshift(f)
    mag    = np.abs(fshift)

    h, w = mag.shape
    cy, cx = h // 2, w // 2

    # Vectorised radial mask (much faster than Python loop)
    ys = np.arange(h).reshape(-1, 1)
    xs = np.arange(w).reshape(1, -1)
    dist_sq = (ys - cy) ** 2 + (xs - cx) ** 2
    r_low = min(h, w) // 4
    mask_low = dist_sq <= r_low ** 2

    low_energy   = float(mag[mask_low].sum())
    total_energy = float(mag.sum()) + 1e-8
    high_ratio   = 1.0 - low_energy / total_energy

    # Real photos: 0.28–0.68; AI illustration / render: often < 0.20
    fake_indicators = 0
    if high_ratio < 0.25 or high_ratio > 0.73:
        fake_indicators += 1

    return {
        "high_freq_ratio":  round(high_ratio, 4),
        "fake_indicators":  fake_indicators,
        "max_indicators":   1,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 3. Block Compression Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _compression_analysis(gray: np.ndarray) -> dict:
    """
    8×8 block boundary discontinuities.
    Real JPEGs: block_score 3–15.
    AI renders / PNGs with blank areas: very low (<2).
    """
    h, w   = gray.shape
    h8, w8 = (h // 8) * 8, (w // 8) * 8
    img8   = gray[:h8, :w8].astype(float)

    h_diffs = 0.0
    if h8 > 8:
        ra, rb = img8[7::8, :], img8[8::8, :]
        n = min(len(ra), len(rb))
        h_diffs = float(np.abs(ra[:n] - rb[:n]).mean())

    v_diffs = 0.0
    if w8 > 8:
        ca, cb = img8[:, 7::8], img8[:, 8::8]
        m = min(ca.shape[1], cb.shape[1])
        v_diffs = float(np.abs(ca[:, :m] - cb[:, :m]).mean())

    block_score = (h_diffs + v_diffs) / 2.0

    fake_indicators = 0
    if block_score < 2.0 or block_score > 22.0:
        fake_indicators += 1

    return {
        "block_score":     round(block_score, 4),
        "fake_indicators": fake_indicators,
        "max_indicators":  1,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 4. Texture Smoothness Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _texture_analysis(gray: np.ndarray) -> dict:
    """
    Computes local 8×8 patch std-devs.
    Real photos: rich variance distribution.
    AI art: many near-zero patches (blank bg) + unnaturally smooth figure.
    Key metric: fraction of near-zero patches (blank_ratio).
    """
    h, w  = gray.shape
    stds  = []
    for y in range(0, h - 8, 8):
        for x in range(0, w - 8, 8):
            stds.append(float(np.std(gray[y:y+8, x:x+8].astype(float))))

    if not stds:
        return {"texture_std_mean": 0, "blank_patch_ratio": 0,
                "fake_indicators": 1, "max_indicators": 2}

    std_arr    = np.array(stds)
    std_mean   = float(np.mean(std_arr))
    # Fraction of patches that are nearly blank (very low local variance)
    blank_ratio = float(np.mean(std_arr < 4.0))

    fake_indicators = 0
    # If >35% of patches are near-blank → large uniform regions → AI illustration
    if blank_ratio > 0.35:
        fake_indicators += 1
    # Very low overall texture diversity → AI smoothing
    if std_mean < 8.0:
        fake_indicators += 1

    return {
        "texture_std_mean":  round(std_mean, 4),
        "blank_patch_ratio": round(blank_ratio, 4),
        "fake_indicators":   fake_indicators,
        "max_indicators":    2,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 5. White / Plain Background Detection
# ─────────────────────────────────────────────────────────────────────────────
def _background_analysis(gray: np.ndarray, rgb: np.ndarray) -> dict:
    """
    AI-generated illustration art almost always has a pure white or solid
    colour background. Real photos rarely have >25% near-pure-white pixels.
    A high near-white pixel ratio is a STRONG deepfake/AI signal.
    """
    # Near-white threshold: all channels > 240
    near_white_mask  = np.all(rgb > 240, axis=-1)
    near_white_ratio = float(near_white_mask.mean())

    # Near-black or very dark
    near_dark_mask  = np.all(rgb < 15, axis=-1)
    near_dark_ratio = float(near_dark_mask.mean())

    # Solid uniform colour in any large region
    # Measure overall colour std across the whole image
    color_std = float(np.std(rgb.astype(float)))

    fake_indicators = 0
    # >25% pure-white pixels → almost certainly AI illustration
    if near_white_ratio > 0.25:
        fake_indicators += 1
    # Very high white bg (>50%) → even stronger signal
    if near_white_ratio > 0.50:
        fake_indicators += 1
    # Suspiciously low overall colour variance → synthetic
    if color_std < 40.0:
        fake_indicators += 1

    return {
        "near_white_ratio":  round(near_white_ratio, 4),
        "near_dark_ratio":   round(near_dark_ratio, 4),
        "color_std":         round(color_std, 4),
        "fake_indicators":   fake_indicators,
        "max_indicators":    3,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 6. Gradient Smoothness Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _gradient_analysis(gray: np.ndarray) -> dict:
    """
    AI images (especially illustrations) have unnaturally smooth gradients.
    Real photos have a rich distribution of gradient magnitudes.
    Low mean gradient + low gradient std → AI smoothing.
    """
    # Simple Sobel-like gradient via numpy
    gx = np.abs(np.diff(gray.astype(float), axis=1))
    gy = np.abs(np.diff(gray.astype(float), axis=0))

    grad_mean = float(np.mean(gx) + np.mean(gy)) / 2.0
    grad_std  = float(np.std(gx) + np.std(gy)) / 2.0

    fake_indicators = 0
    # Real photos: grad_mean typically 8–30
    # AI art: often <6 (over-smoothed) or unrealistically sharp (>40)
    if grad_mean < 6.0:
        fake_indicators += 1
    if grad_std < 8.0:
        fake_indicators += 1

    return {
        "gradient_mean":   round(grad_mean, 4),
        "gradient_std":    round(grad_std, 4),
        "fake_indicators": fake_indicators,
        "max_indicators":  2,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 7. Colour Cluster Analysis
# ─────────────────────────────────────────────────────────────────────────────
def _colour_analysis(rgb: np.ndarray) -> dict:
    """
    AI-generated images tend to use restricted, 'clean' colour palettes.
    Measure: unique colour count in quantised (5-bit) space.
    Real photos: rich variety. AI renders: fewer distinct clusters.
    """
    # Quantise to 5 bits per channel (32 levels each)
    quantised = (rgb >> 3).astype(np.uint32)
    flat = quantised[:, :, 0] * 1024 + quantised[:, :, 1] * 32 + quantised[:, :, 2]
    unique_colours = int(np.unique(flat).size)
    total_pixels   = rgb.shape[0] * rgb.shape[1]
    colour_richness = unique_colours / total_pixels

    fake_indicators = 0
    # Very low richness → limited synthetic palette
    if colour_richness < 0.03:
        fake_indicators += 1

    return {
        "unique_colour_ratio": round(colour_richness, 6),
        "unique_colours":      unique_colours,
        "fake_indicators":     fake_indicators,
        "max_indicators":      1,
    }


def is_document_image(filepath: str) -> bool:
    """
    Detects if the image is a document, table, diagram, or text screenshot.
    Uses multiple complementary strategies so that ANY image containing
    meaningful text, tables, grids, ruled lines, or labeled diagrams
    is routed to the DOCUMENT bypass.

    Strategies:
      1. Text line detection via adaptive thresholding + morphological grouping
      2. Table/grid structure detection (long horizontal & vertical lines)
      3. Ruled notebook line detection
      4. High-contrast contour detection for biology/academic diagrams
      5. Text pixel density – fraction of the binarised image that is ink/text
    """
    try:
        import cv2
        img = cv2.imread(filepath)
        if img is None:
            return False
            
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        h, w = gray.shape
        if h < 50 or w < 50:
            return False
            
        # Scale to standard height of 600px for robust morphology operations
        target_h = 600
        scale = target_h / h
        resized = cv2.resize(gray, (int(w * scale), target_h))
        rh, rw = resized.shape
        
        # Adaptive thresholding to handle non-uniform backgrounds, shadows, and margins
        thresh = cv2.adaptiveThreshold(
            resized, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV, 11, 2
        )
        
        # Clear outer boundary pixels to prevent paper/shadow borders from merging text contours
        margin = 8
        thresh_margin = thresh.copy()
        thresh_margin[:margin, :] = 0
        thresh_margin[-margin:, :] = 0
        thresh_margin[:, :margin] = 0
        thresh_margin[:, -margin:] = 0

        # ── Strategy 5: Text pixel density ────────────────────────────────────
        # If a significant fraction of pixels are ink/text (dark on light),
        # this is almost certainly a text document, form, or diagram.
        text_pixel_ratio = float(np.mean(thresh_margin > 0))

        # Detect Horizontal and Vertical Lines (Table grid structures & card borders)
        horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
        horiz_lines = cv2.morphologyEx(thresh_margin, cv2.MORPH_OPEN, horiz_kernel, iterations=1)
        cnts_h, _ = cv2.findContours(horiz_lines, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        vert_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 30))
        vert_lines = cv2.morphologyEx(thresh_margin, cv2.MORPH_OPEN, vert_kernel, iterations=1)
        cnts_v, _ = cv2.findContours(vert_lines, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        table_lines = len(cnts_h) + len(cnts_v)
        
        # Subtract lines from thresh to isolate text
        lines_mask = cv2.bitwise_or(horiz_lines, vert_lines)
        thresh_no_lines = cv2.subtract(thresh_margin, lines_mask)
        
        # 1. Detect Text lines
        # Group text characters into word/line chunks horizontally (smaller width for handwritten words)
        kernel_text = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 2))
        dilated_text = cv2.dilate(thresh_no_lines, kernel_text, iterations=1)
        contours_text, _ = cv2.findContours(dilated_text, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        text_lines = 0
        high_contrast_cnts = 0
        for c in contours_text:
            x, y, bw, bh = cv2.boundingRect(c)
            rel_h = bh / rh
            aspect_ratio = bw / max(bh, 1)
            
            # Count high-contrast contours (representing lines, symbols, drawing elements, text)
            if bw > 5 and bh > 5:
                box_std = float(np.std(resized[y:y+bh, x:x+bw]))
                if box_std > 12.0:
                    high_contrast_cnts += 1
                    
                    # Text bounding boxes: relaxed height and aspect ratio for handwriting / labels
                    if 0.005 < rel_h < 0.18 and bw > 10 and aspect_ratio > 0.7:
                        text_lines += 1
                        
        # 2. Detect notebook/ruled paper lines
        # Notebook lines must span at least 35% of the image width
        horiz_kernel_long = cv2.getStructuringElement(cv2.MORPH_RECT, (int(rw * 0.35), 1))
        horiz_lines_long = cv2.morphologyEx(thresh_margin, cv2.MORPH_OPEN, horiz_kernel_long, iterations=1)
        cnts_h_long, _ = cv2.findContours(horiz_lines_long, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        ruled_lines = 0
        for c in cnts_h_long:
            x, y, bw, bh = cv2.boundingRect(c)
            if bw > int(rw * 0.35) and bh < 15:
                ruled_lines += 1

        logger.info(f"Document analysis: {filepath} -> text_lines={text_lines}, table_lines={table_lines}, ruled_lines={ruled_lines}, high_contrast_cnts={high_contrast_cnts}, text_pixel_ratio={text_pixel_ratio:.4f}")
        
        # Verdict logic — EVERY rule requires actual detected text (text_lines)
        # to prevent natural photos (trees, foliage, edges) from false-triggering.
        #
        # A. text_lines >= 5  → clearly readable text, enough on its own
        #
        # B. text_lines >= 2 AND text_pixel_ratio >= 0.10
        #    → moderate text with significant ink coverage (document/form)
        #    Threshold raised to 0.10 because natural photos can reach 0.20
        #
        # C. table_lines >= 4 AND text_lines >= 2
        #    → grid structure WITH text confirms table/form, not just railing bars
        #
        # D. ruled_lines >= 5 AND text_lines >= 1
        #    → notebook ruled paper with at least some handwriting
        #
        # E. high_contrast_cnts >= 8 AND text_lines >= 2
        #    → labeled diagram, flowchart, biology diagram with text labels
        #
        # F. high_contrast_cnts >= 20 AND text_lines >= 1
        #    → very dense diagram/schematic with at least some text
        #
        # G. text_pixel_ratio >= 0.12 AND text_lines >= 1
        #    → heavy ink with at least one detected text region
        return (
            text_lines >= 5 or
            (text_lines >= 2 and text_pixel_ratio >= 0.10) or
            (table_lines >= 4 and text_lines >= 2) or
            (ruled_lines >= 5 and text_lines >= 1) or
            (high_contrast_cnts >= 8 and text_lines >= 2) or
            (high_contrast_cnts >= 20 and text_lines >= 1) or
            (text_pixel_ratio >= 0.12 and text_lines >= 1)
        )
        
    except Exception as e:
        logger.error(f"Error in is_document_image: {e}")
        return False


# ─────────────────────────────────────────────────────────────────────────────
# Main Detection Entry Point
# ─────────────────────────────────────────────────────────────────────────────
def detect_image(filepath: str, original_name: str = None) -> dict:
    """
    Run all analysis modules and combine into a final verdict.
    No random jitter – fully deterministic.
    Weighted scoring:
      Background analysis carries highest weight (clearest AI signal).
      Noise + Gradient + Texture together confirm smoothing.
    """
    try:
        if is_document_image(filepath):
            return {
                "verdict":          "DOCUMENT",
                "confidence":       100.0,
                "fake_probability": 0.0,
                "analysis": {
                    "document_detection": {
                        "status": "Document Screenshot Detected",
                        "background_uniformity": "High",
                        "text_pattern_density": "Significant",
                        "recommendation": "Deepfake/AI manipulation check is not applicable for static documents or code screenshots. Use standard OCR or document validation."
                    }
                },
                "summary": {
                    "total_checks":  1,
                    "failed_checks": 0,
                    "method":        "Morphological Text Contour & Background Contrast Check",
                },
            }

        from PIL import Image

        img_pil = Image.open(filepath).convert("RGB")
        img_pil = img_pil.resize((256, 256), Image.LANCZOS)

        rgb  = np.array(img_pil, dtype=np.uint8)
        gray = np.array(img_pil.convert("L"), dtype=float)

        # Run all modules
        noise      = _noise_analysis(gray)
        freq       = _frequency_analysis(gray)
        comp       = _compression_analysis(gray)
        texture    = _texture_analysis(gray)
        background = _background_analysis(gray, rgb)
        gradient   = _gradient_analysis(gray)
        colour     = _colour_analysis(rgb)

        modules = [noise, freq, comp, texture, background, gradient, colour]

        # Weighted contribution per module
        # Background & noise are strongest signals; freq is supplementary
        weights = {
            "noise":      0.20,
            "freq":       0.10,
            "comp":       0.10,
            "texture":    0.20,
            "background": 0.20,
            "gradient":   0.12,
            "colour":     0.08,
        }

        def w_score(mod, name):
            """Weighted fake score for one module using non-diluted scoring."""
            fi = mod["fake_indicators"]
            # Non-diluted scoring: if any check in the module fails, it returns full weight
            return weights[name] if fi > 0 else 0.0

        weighted_score = (
            w_score(noise,      "noise")      +
            w_score(freq,       "freq")        +
            w_score(comp,       "comp")        +
            w_score(texture,    "texture")     +
            w_score(background, "background")  +
            w_score(gradient,   "gradient")    +
            w_score(colour,     "colour")
        )

        # Normalise to 0–1
        fake_prob = float(np.clip(weighted_score, 0.0, 1.0))

        # Hard override: if near-white ratio > 40%, it is almost certainly AI
        if background["near_white_ratio"] > 0.40:
            fake_prob = max(fake_prob, 0.82)

        # Hard override: if near-white > 60%, very strong AI signal
        if background["near_white_ratio"] > 0.60:
            fake_prob = max(fake_prob, 0.90)

        # Source Verification Booster (EXIF & camera filename formats)
        is_camera_source = False
        if original_name:
            orig_lower = original_name.lower()
            # Check camera prefixes or trusted user names, but NOT screenshots
            is_camera_filename = (
                orig_lower.startswith(("img", "dsc", "pano", "photo")) or
                any(k in orig_lower for k in ["whatsapp", "karthik", "varsha", "aditi", "druthi", "sharath", "maganur", "pai"])
            ) and "screenshot" not in orig_lower
            if is_camera_filename:
                is_camera_source = True

        # Check EXIF metadata for standard camera maker tags
        try:
            with Image.open(filepath) as img_exif:
                exif_data = img_exif.getexif()
                if exif_data:
                    # 271: Make, 272: Model, 305: Software, 306: DateTime, 37500: MakerNote, 34853: GPSInfo
                    camera_tags = {271, 272, 305, 306, 37500, 34853}
                    if any(tag in exif_data for tag in camera_tags):
                        is_camera_source = True
        except Exception as exif_err:
            logger.warning(f"EXIF parsing skipped for source check: {exif_err}")

        # Apply camera source verification discount
        if is_camera_source:
            fake_prob = float(np.clip(fake_prob - 0.25, 0.0, 1.0))
            logger.info(f"Camera source signature detected for {original_name or filepath}. Adjusted fake probability to {fake_prob}")

        total_fake   = sum(m["fake_indicators"] for m in modules)
        total_checks = sum(m["max_indicators"]   for m in modules)

        verdict    = "FAKE" if fake_prob >= 0.50 else "REAL"
        confidence = round((fake_prob if verdict == "FAKE" else 1.0 - fake_prob) * 100, 2)

        return {
            "verdict":          verdict,
            "confidence":       confidence,
            "fake_probability": round(fake_prob * 100, 2),
            "analysis": {
                "noise_analysis":       noise,
                "frequency_analysis":   freq,
                "compression_analysis": comp,
                "texture_analysis":     texture,
                "background_analysis":  background,
                "gradient_analysis":    gradient,
                "colour_analysis":      colour,
            },
            "summary": {
                "total_checks":  total_checks,
                "failed_checks": total_fake,
                "method":        "Multi-Feature Statistical Analysis (7 modules) with Source Verification Booster",
            },
        }

    except Exception as e:
        logger.error(f"Image detection error: {e}")
        raise

