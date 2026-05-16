export default function ActivityPage() {
  return (
    <div className="max-w-6xl mx-auto">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Activity Feed</h1>
        <p className="text-gray-400">Real-time logs of agent operations.</p>
      </header>
      
      <div className="bg-gray-900 border border-gray-800 rounded-xl p-6 shadow-xl font-mono text-sm">
        <div className="text-gray-500 mb-4">// System logs stream</div>
        <div className="space-y-3">
          <div className="flex">
            <span className="text-blue-400 w-24 flex-shrink-0">[10:04:22]</span>
            <span className="text-purple-400 mr-2">[AGENT_LEAD]</span>
            <span className="text-gray-300">Fetched 42 new leads from Google Maps API</span>
          </div>
          <div className="flex">
            <span className="text-blue-400 w-24 flex-shrink-0">[10:05:10]</span>
            <span className="text-green-400 mr-2">[AGENT_OUTREACH]</span>
            <span className="text-gray-300">Sent personalized email to contact@acme.com</span>
          </div>
          <div className="flex">
            <span className="text-blue-400 w-24 flex-shrink-0">[10:12:45]</span>
            <span className="text-yellow-400 mr-2">[AGENT_QUALIFY]</span>
            <span className="text-gray-300">Analyzed reply from stark.com - Score: 9/10 - Intent: interested</span>
          </div>
        </div>
      </div>
    </div>
  );
}
