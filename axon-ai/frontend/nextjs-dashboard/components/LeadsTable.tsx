export function LeadsTable() {
  const mockLeads = [
    { id: 1, company: 'Stark Industries', contact: 'Tony', email: 'tony@stark.com', score: 9, status: 'qualified' },
    { id: 2, company: 'Wayne Enterprises', contact: 'Bruce', email: 'bruce@wayne.com', score: 6, status: 'contacted' },
    { id: 3, company: 'Oscorp', contact: 'Norman', email: 'norman@oscorp.com', score: 2, status: 'cold' },
  ];

  return (
    <div className="overflow-x-auto rounded-xl border border-gray-800 bg-gray-900 shadow-xl">
      <table className="w-full text-left text-sm text-gray-400">
        <thead className="bg-gray-900/50 text-xs uppercase text-gray-500 border-b border-gray-800">
          <tr>
            <th className="px-6 py-4 font-medium text-gray-300">Company</th>
            <th className="px-6 py-4 font-medium text-gray-300">Contact</th>
            <th className="px-6 py-4 font-medium text-gray-300">Score</th>
            <th className="px-6 py-4 font-medium text-gray-300">Status</th>
            <th className="px-6 py-4 font-medium text-gray-300 text-right">Actions</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-800">
          {mockLeads.map((lead) => (
            <tr key={lead.id} className="hover:bg-gray-800/50 transition-colors">
              <td className="px-6 py-4 font-medium text-white">{lead.company}</td>
              <td className="px-6 py-4">{lead.email}</td>
              <td className="px-6 py-4">
                <div className="flex items-center">
                  <div className={`h-2 w-full rounded-full bg-gray-700 max-w-[50px] mr-2`}>
                    <div className={`h-2 rounded-full ${lead.score >= 7 ? 'bg-green-500' : lead.score >= 4 ? 'bg-yellow-500' : 'bg-red-500'}`} style={{ width: `${(lead.score/10)*100}%` }}></div>
                  </div>
                  {lead.score}/10
                </div>
              </td>
              <td className="px-6 py-4">
                <span className={`px-2 py-1 rounded-full text-xs font-medium border ${
                  lead.status === 'qualified' ? 'bg-green-500/10 text-green-400 border-green-500/20' :
                  lead.status === 'contacted' ? 'bg-blue-500/10 text-blue-400 border-blue-500/20' :
                  'bg-gray-500/10 text-gray-400 border-gray-500/20'
                }`}>
                  {lead.status}
                </span>
              </td>
              <td className="px-6 py-4 text-right">
                <button className="text-blue-400 hover:text-blue-300 mr-3">Retry</button>
                <button className="text-red-400 hover:text-red-300">Block</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
