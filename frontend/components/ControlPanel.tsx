'use client';

import React, { useState } from 'react';
import { MicIcon, StopIcon, SendIcon } from 'react-icons/lib/all';

interface ControlPanelProps {
  isListening: boolean;
  isSpeaking: boolean;
  onStartListening: () => void;
  onStopListening: () => void;
  onTextSubmit: (text: string) => void;
  transcript: string;
  setTranscript: (text: string) => void;
}

export default function ControlPanel({
  isListening,
  isSpeaking,
  onStartListening,
  onStopListening,
  onTextSubmit,
  transcript,
  setTranscript,
}: ControlPanelProps) {
  const [textInput, setTextInput] = useState('');

  const handleSendText = () => {
    if (textInput.trim()) {
      onTextSubmit(textInput);
      setTextInput('');
    }
  };

  return (
    <div className="border-t border-slate-700 bg-slate-900/50 backdrop-blur-md p-6">
      <div className="space-y-4">
        {/* Text Input */}
        <div className="flex gap-3">
          <input
            type="text"
            value={textInput}
            onChange={(e) => setTextInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendText()}
            placeholder="Type your message here..."
            className="flex-1 bg-slate-800/50 border border-slate-600/50 text-slate-100 placeholder-slate-500 py-3 px-4 rounded-lg focus:outline-none focus:border-blue-500/50 transition"
          />
          <button
            onClick={handleSendText}
            className="bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 text-white py-3 px-6 rounded-lg flex items-center gap-2 transition"
          >
            <SendIcon size={18} />
            Send
          </button>
        </div>

        {/* Voice Controls */}
        <div className="flex gap-3">
          {isListening ? (
            <button
              onClick={onStopListening}
              className="flex-1 bg-gradient-to-r from-red-600 to-red-700 hover:from-red-700 hover:to-red-800 text-white py-4 px-6 rounded-lg flex items-center justify-center gap-3 transition font-semibold text-lg"
            >
              <div className="w-3 h-3 bg-white rounded-full animate-pulse" />
              <StopIcon size={20} />
              Stop Listening
            </button>
          ) : (
            <button
              onClick={onStartListening}
              className="flex-1 bg-gradient-to-r from-green-600 to-green-700 hover:from-green-700 hover:to-green-800 text-white py-4 px-6 rounded-lg flex items-center justify-center gap-3 transition font-semibold text-lg"
            >
              <MicIcon size={20} />
              Start Listening
            </button>
          )}
        </div>

        {/* Transcript Display */}
        {(isListening || transcript) && (
          <div className="bg-slate-800/30 border border-slate-600/50 rounded-lg p-4">
            <p className="text-xs text-slate-400 uppercase tracking-wider mb-2">
              {isListening ? '🔴 Listening...' : '📝 Transcript'}
            </p>
            <p className="text-slate-100 text-sm italic">
              {transcript || 'Waiting for audio...'}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
