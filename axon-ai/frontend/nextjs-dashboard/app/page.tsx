import Link from 'next/link';

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-gradient-to-br from-gray-900 to-black text-white">
      <div className="z-10 max-w-5xl w-full items-center justify-between font-mono text-sm lg:flex flex-col text-center">
        <h1 className="text-6xl font-bold tracking-tighter mb-4 bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-600">
          AXON AI
        </h1>
        <p className="text-xl text-gray-400 mb-8 max-w-2xl">
          The Fully Autonomous Revenue System. Zero daily human intervention. Zero monthly stack costs.
        </p>
        
        <div className="flex gap-4">
          <Link 
            href="/dashboard"
            className="px-6 py-3 rounded-full bg-white text-black font-semibold hover:bg-gray-200 transition-colors"
          >
            Enter Dashboard
          </Link>
        </div>
      </div>
    </main>
  );
}
