import type { Metadata } from "next";
import Link from "next/link";

import "./globals.css";

export const metadata: Metadata = {
  title: "BreadCup",
  description: "World Cup prediction market intelligence powered by Elo simulation.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen bg-slate-950 text-slate-100">
          <header className="border-b border-white/10 bg-slate-950/90">
            <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
              <Link href="/" className="text-lg font-semibold tracking-tight text-white">
                BreadCup
              </Link>
              <div className="flex items-center gap-5 text-sm text-slate-400">
                <Link href="/" className="transition hover:text-white">
                  Dashboard
                </Link>
                <Link href="/methodology" className="transition hover:text-white">
                  Methodology
                </Link>
              </div>
            </nav>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
