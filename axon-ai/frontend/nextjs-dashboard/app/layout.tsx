import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'AXON AI - Autonomous Revenue System',
  description: 'Zero-cost stack AI automation dashboard',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="antialiased min-h-screen bg-gray-950 text-gray-100">
        {children}
      </body>
    </html>
  );
}
