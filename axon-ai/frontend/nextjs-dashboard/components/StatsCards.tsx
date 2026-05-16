export function StatsCards() {
  const stats = [
    { label: 'Total MRR', value: '₹1,20,000', trend: '+15%', color: 'from-green-500 to-emerald-700' },
    { label: 'Active Clients', value: '24', trend: '+2', color: 'from-blue-500 to-indigo-700' },
    { label: 'Qualified Leads', value: '142', trend: 'steady', color: 'from-purple-500 to-fuchsia-700' },
    { label: 'Agent Uptime', value: '99.9%', trend: '', color: 'from-gray-700 to-gray-900' },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {stats.map((stat, i) => (
        <div key={i} className="relative overflow-hidden rounded-xl bg-gray-900 border border-gray-800 p-6 shadow-xl group">
          <div className={`absolute top-0 right-0 w-32 h-32 bg-gradient-to-br ${stat.color} opacity-10 rounded-bl-full transform translate-x-8 -translate-y-8 group-hover:scale-110 transition-transform duration-500`} />
          <h4 className="text-gray-400 text-sm font-medium">{stat.label}</h4>
          <div className="mt-4 flex items-end justify-between">
            <span className="text-3xl font-bold text-white">{stat.value}</span>
            {stat.trend && (
              <span className={`text-sm ${stat.trend.startsWith('+') ? 'text-green-400' : 'text-gray-400'}`}>
                {stat.trend}
              </span>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}
