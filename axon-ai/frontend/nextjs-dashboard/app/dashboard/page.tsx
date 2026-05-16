import { StatsCards } from '@/components/StatsCards';

export default function DashboardOverview() {
  return (
    <div className="max-w-6xl mx-auto">
      <header className="mb-8 flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Command Center</h1>
          <p className="text-gray-400">Monitor your autonomous revenue system.</p>
        </div>
        <button className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition shadow-[0_0_15px_rgba(37,99,235,0.5)]">
          Force Lead Generation
        </button>
      </header>
      
      <StatsCards />
      
      <div className="grid grid-cols-3 gap-6 mt-8">
        <div className="col-span-2 bg-gray-900 border border-gray-800 rounded-xl p-6 shadow-xl">
          <h3 className="text-xl font-semibold mb-4 text-gray-200">Revenue Growth (MRR)</h3>
          <div className="h-64 flex items-center justify-center text-gray-600 border border-dashed border-gray-700 rounded-lg">
            Chart Placeholder
          </div>
        </div>
        
        <div className="col-span-1 bg-gray-900 border border-gray-800 rounded-xl p-6 shadow-xl">
          <h3 className="text-xl font-semibold mb-4 text-gray-200">Recent Activity</h3>
          <ul className="space-y-4">
            <li className="text-sm border-l-2 border-blue-500 pl-3 py-1">
              <span className="text-gray-400">10 mins ago</span>
              <p>Email sent to Acme Corp</p>
            </li>
            <li className="text-sm border-l-2 border-green-500 pl-3 py-1">
              <span className="text-gray-400">1 hour ago</span>
              <p>Payment received from GlobalTech (₹12,000)</p>
            </li>
            <li className="text-sm border-l-2 border-purple-500 pl-3 py-1">
              <span className="text-gray-400">3 hours ago</span>
              <p>Lead Gen Agent found 42 new prospects</p>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
}
