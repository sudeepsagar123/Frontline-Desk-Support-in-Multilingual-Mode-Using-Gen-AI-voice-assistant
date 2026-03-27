import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Frontline Desk Support - Voice Assistant",
  description: "Advanced multilingual AI-powered voice assistant for frontline support",
  keywords: "voice assistant, support, AI, multilingual, customer service",
  viewport: "width=device-width, initial-scale=1",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <meta charSet="utf-8" />
        <meta name="theme-color" content="#000000" />
      </head>
      <body className="bg-gradient-to-br from-slate-900 to-slate-800">
        {children}
      </body>
    </html>
  );
}
