'use client';

import React from 'react';
import { ChevronDownIcon } from 'react-icons/lib/all';

interface Language {
  code: string;
  name: string;
  flag: string;
}

const languages: Language[] = [
  { code: 'en', name: 'English', flag: '🇺🇸' },
  { code: 'es', name: 'Spanish', flag: '🇪🇸' },
  { code: 'fr', name: 'French', flag: '🇫🇷' },
  { code: 'de', name: 'German', flag: '🇩🇪' },
  { code: 'zh', name: 'Mandarin', flag: '🇨🇳' },
  { code: 'hi', name: 'Hindi', flag: '🇮🇳' },
  { code: 'ar', name: 'Arabic', flag: '🇸🇦' },
  { code: 'pt', name: 'Portuguese', flag: '🇵🇹' },
  { code: 'ja', name: 'Japanese', flag: '🇯🇵' },
  { code: 'ru', name: 'Russian', flag: '🇷🇺' },
];

interface LanguageSelectorProps {
  currentLanguage: string;
  onLanguageChange: (code: string) => void;
}

export default function LanguageSelector({ 
  currentLanguage, 
  onLanguageChange 
}: LanguageSelectorProps) {
  const current = languages.find(l => l.code === currentLanguage);

  return (
    <div className="w-full">
      <label className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
        Language
      </label>
      <div className="relative mt-2">
        <select
          value={currentLanguage}
          onChange={(e) => onLanguageChange(e.target.value)}
          className="w-full appearance-none bg-gradient-to-r from-blue-900/30 to-purple-900/30 border border-slate-600/50 hover:border-slate-500/50 text-slate-100 py-2 px-3 rounded-lg cursor-pointer transition"
        >
          {languages.map((lang) => (
            <option key={lang.code} value={lang.code}>
              {lang.flag} {lang.name}
            </option>
          ))}
        </select>
        <ChevronDownIcon className="absolute right-2 top-2.5 text-slate-400 pointer-events-none" size={18} />
      </div>
    </div>
  );
}
