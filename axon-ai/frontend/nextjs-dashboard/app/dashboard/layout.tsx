import Link from 'next/link';

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className="flex h-screen bg-gray-950 text-white">
      {/* Sidebar */}
      <aside className="w-64 border-r border-gray-800 bg-gray-900/50 p-6 flex flex-col">
        <h2 className="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-600 mb-8">
          AXON AI
        </h2>
        
        <nav className="flex-1 space-y-2">
          <Link href="/dashboard" className="block px-4 py-2 rounded-lg hover:bg-gray-800 transition">
            Overview
          </Link>
          <Link href="/dashboard/leads" className="block px-4 py-2 rounded-lg hover:bg-gray-800 transition">
            Leads pipeline
          </Link>
          <Link href="/dashboard/clients" className="block px-4 py-2 rounded-lg hover:bg-gray-800 transition">
            Active Clients
          </Link>
          <Link href="/dashboard/activity" className="block px-4 py-2 rounded-lg hover:bg-gray-800 transition">
            Activity Logs
          </Link>
        </nav>
        
        <div className="mt-auto pt-6 border-t border-gray-800">
          <div className="text-xs text-gray-500">Autonomous System: Online</div>
          <div className="text-xs text-green-500 flex items-center mt-1">
            <span className="w-2 h-2 rounded-full bg-green-500 mr-2"></span>
            0 Errors
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-8">
        {children}
      </main>
    </div>
  );
}
