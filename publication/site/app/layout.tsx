import type { Metadata } from "next";
import "./globals.css";
import { sitePath } from '@/lib/site-path';

export const metadata: Metadata = {
  title: "SDLC Governance Kit",
  description: "The SGK handbook for governed software delivery and AI-assisted development.",
  icons: {
    icon: sitePath("/favicon.svg"),
    shortcut: sitePath("/favicon.svg"),
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  );
}
