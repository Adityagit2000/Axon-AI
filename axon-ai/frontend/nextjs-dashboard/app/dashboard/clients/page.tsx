export default function ClientsPage() {
  return (
    <div className="max-w-6xl mx-auto">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Active Clients</h1>
        <p className="text-gray-400">Manage subscriptions and delivery status.</p>
      </header>
      
      <div className="bg-gray-900 border border-gray-800 rounded-xl p-8 text-center shadow-xl">
        <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-blue-500/10 text-blue-400 mb-4">
          <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"></path></svg>
        </div>
        <h3 className="text-xl font-medium text-white mb-2">Clients module initialized</h3>
        <p className="text-gray-400 max-w-md mx-auto">
          Clients will automatically appear here once Razorpay payment is captured and the delivery agent completes onboarding.
        </p>
      </div>
    </div>
  );
}
