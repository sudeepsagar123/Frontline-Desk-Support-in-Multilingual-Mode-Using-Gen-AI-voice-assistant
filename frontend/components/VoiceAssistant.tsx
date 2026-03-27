'use client';

import React, { useState, useRef, useEffect } from 'react';
import { MicIcon, StopIcon, VolumeIcon, SettingsIcon } from 'react-icons/lib/all';
import ConversationPanel from './ConversationPanel';
import LanguageSelector from './LanguageSelector';
import VizualizationPanel from './VizualizationPanel';
import ControlPanel from './ControlPanel';
import toast from 'react-hot-toast';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  language: string;
  timestamp: string;
}

export default function VoiceAssistant() {
  const [isListening, setIsListening] = useState(false);
  const [language, setLanguage] = useState('en');
  const [messages, setMessages] = useState<Message[]>([]);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [audioLevel, setAudioLevel] = useState(0);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const audioContextRef = useRef<AudioContext | null>(null);
  const analyserRef = useRef<AnalyserNode | null>(null);

  // Initialize audio context
  useEffect(() => {
    const initAudio = async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const context = new (window.AudioContext || (window as any).webkitAudioContext)();
        const analyser = context.createAnalyser();
        const source = context.createMediaStreamSource(stream);
        source.connect(analyser);

        audioContextRef.current = context;
        analyserRef.current = analyser;

        // Monitor audio levels
        const dataArray = new Uint8Array(analyser.frequencyBinCount);
        const monitor = () => {
          analyser.getByteFrequencyData(dataArray);
          const average = dataArray.reduce((a, b) => a + b) / dataArray.length;
          setAudioLevel(average / 255);
          requestAnimationFrame(monitor);
        };
        monitor();

        // Setup MediaRecorder
        const mediaRecorder = new MediaRecorder(stream);
        mediaRecorderRef.current = mediaRecorder;

        mediaRecorder.ondataavailable = (event) => {
          // Handle audio data
        };
      } catch (err) {
        toast.error('Microphone access denied');
      }
    };

    initAudio();
  }, []);

  // Start listening
  const handleStartListening = async () => {
    try {
      setIsListening(true);
      setTranscript('');
      if (mediaRecorderRef.current) {
        mediaRecorderRef.current.start();
      }
      toast.success('Listening...');
    } catch (err) {
      toast.error('Failed to start listening');
      setIsListening(false);
    }
  };

  // Stop listening
  const handleStopListening = async () => {
    try {
      setIsListening(false);
      if (mediaRecorderRef.current) {
        mediaRecorderRef.current.stop();
      }

      // Simulate transcription
      const userMessage: Message = {
        id: Date.now().toString(),
        role: 'user',
        content: transcript || 'Audio message received',
        language,
        timestamp: new Date().toISOString(),
      };

      setMessages([...messages, userMessage]);

      // Simulate AI response
      setTimeout(() => {
        const aiMessage: Message = {
          id: (Date.now() + 1).toString(),
          role: 'assistant',
          content: 'Thank you for your message. How can I assist you today?',
          language,
          timestamp: new Date().toISOString(),
        };
        setMessages((prev) => [...prev, aiMessage]);
      }, 500);

      toast.success('Message sent');
    } catch (err) {
      toast.error('Failed to process audio');
    }
  };

  // Text input handler
  const handleTextInput = async (text: string) => {
    if (!text.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: text,
      language,
      timestamp: new Date().toISOString(),
    };

    setMessages([...messages, userMessage]);

    // Simulate AI response
    setTimeout(() => {
      const aiMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: 'This is an AI response to your query.',
        language,
        timestamp: new Date().toISOString(),
      };
      setMessages((prev) => [...prev, aiMessage]);
    }, 500);
  };

  return (
    <div className="flex h-screen w-full bg-gradient-to-br from-slate-950 via-slate-900 to-slate-800">
      {/* Left Sidebar */}
      <div className="w-64 bg-slate-900/50 backdrop-blur-md border-r border-slate-700 flex flex-col">
        <div className="p-6 border-b border-slate-700">
          <h1 className="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-600">
            🎤 Voice Desk
          </h1>
          <p className="text-xs text-slate-400 mt-1">AI-Powered Support</p>
        </div>

        {/* Language Selector */}
        <div className="p-4 border-b border-slate-700">
          <LanguageSelector 
            currentLanguage={language}
            onLanguageChange={setLanguage}
          />
        </div>

        {/* Quick Stats */}
        <div className="flex-1 p-4 space-y-3">
          <div className="bg-gradient-to-br from-blue-900/20 to-blue-900/10 border border-blue-700/50 rounded-lg p-3">
            <p className="text-xs text-slate-400">Messages</p>
            <p className="text-2xl font-bold text-blue-400">{messages.length}</p>
          </div>
          <div className="bg-gradient-to-br from-green-900/20 to-green-900/10 border border-green-700/50 rounded-lg p-3">
            <p className="text-xs text-slate-400">Audio Level</p>
            <div className="w-full bg-slate-700 rounded-full h-2 mt-2">
              <div
                className="bg-gradient-to-r from-green-400 to-green-600 h-2 rounded-full transition-all"
                style={{ width: `${audioLevel * 100}%` }}
              />
            </div>
          </div>
        </div>

        {/* Settings */}
        <div className="p-4 border-t border-slate-700">
          <button className="w-full flex items-center justify-center gap-2 bg-slate-700/50 hover:bg-slate-600/50 text-slate-300 py-2 px-4 rounded-lg transition">
            <SettingsIcon size={16} />
            <span className="text-sm">Settings</span>
          </button>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <div className="bg-slate-900/50 backdrop-blur-md border-b border-slate-700 px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl font-semibold text-white">Support Assistant</h2>
              <p className="text-sm text-slate-400">Real-time conversation support</p>
            </div>
            <VizualizationPanel audioLevel={audioLevel} isListening={isListening} />
          </div>
        </div>

        {/* Conversation Area */}
        <div className="flex-1 flex flex-col overflow-hidden">
          <ConversationPanel messages={messages} />

          {/* Control Panel */}
          <ControlPanel
            isListening={isListening}
            isSpeaking={isSpeaking}
            onStartListening={handleStartListening}
            onStopListening={handleStopListening}
            onTextSubmit={handleTextInput}
            transcript={transcript}
            setTranscript={setTranscript}
          />
        </div>
      </div>
    </div>
  );
}
