'use client';

import React, { useEffect, useState } from 'react';

interface VizualizationPanelProps {
  audioLevel: number;
  isListening: boolean;
}

export default function VizualizationPanel({
  audioLevel,
  isListening,
}: VizualizationPanelProps) {
  const [bars, setBars] = useState<number[]>(Array(20).fill(0));

  useEffect(() => {
    const interval = setInterval(() => {
      setBars((prev) => {
        const newBars = [...prev];
        newBars.shift();
        newBars.push(isListening ? Math.random() * audioLevel : 0);
        return newBars;
      });
    }, 100);

    return () => clearInterval(interval);
  }, [audioLevel, isListening]);

  return (
    <div className="flex items-center gap-1 h-12">
      {bars.map((bar, idx) => (
        <div
          key={idx}
          className="w-1 bg-gradient-to-t from-blue-500 to-purple-500 rounded-full transition-all duration-100"
          style={{
            height: `${Math.max(8, bar * 40)}px`,
            opacity: isListening ? 1 : 0.3,
          }}
        />
      ))}
    </div>
  );
}
