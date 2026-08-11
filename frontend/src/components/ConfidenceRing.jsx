import React from 'react';

/**
 * Animated SVG confidence ring (donut chart).
 * Props: value (0-100), size, color, label
 */
export default function ConfidenceRing({ value = 0, size = 120, color = 'var(--clr-primary)', label = '' }) {
  const radius      = (size - 12) / 2;
  const circumference = 2 * Math.PI * radius;
  const offset       = circumference - (value / 100) * circumference;

  const getColor = (v) => {
    if (v >= 80) return 'var(--clr-danger)';
    if (v >= 50) return 'var(--clr-warning)';
    return 'var(--clr-success)';
  };

  const ringColor = color === 'auto' ? getColor(value) : color;

  return (
    <div className="conf-ring-wrap">
      <svg width={size} height={size} style={{ transform: 'rotate(-90deg)' }}>
        {/* Track */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke="var(--bg-surface-2)"
          strokeWidth={10}
        />
        {/* Fill */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke={ringColor}
          strokeWidth={10}
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          style={{
            transition: 'stroke-dashoffset 1.2s cubic-bezier(0.4,0,0.2,1)',
            filter: `drop-shadow(0 0 6px ${ringColor})`,
          }}
        />
        {/* Centre text — counter-rotate */}
        <text
          x="50%"
          y="50%"
          textAnchor="middle"
          dominantBaseline="middle"
          fontSize={size * 0.22}
          fontWeight="900"
          fill={ringColor}
          style={{ transform: `rotate(90deg)`, transformOrigin: '50% 50%', fontFamily: 'var(--font-heading)' }}
        >
          {Math.round(value)}%
        </text>
      </svg>
      {label && <span className="conf-ring-label">{label}</span>}
    </div>
  );
}
