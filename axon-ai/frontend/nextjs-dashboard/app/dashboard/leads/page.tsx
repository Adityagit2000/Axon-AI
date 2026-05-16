import { LeadsTable } from '@/components/LeadsTable';

export default function LeadsPage() {
  return (
    <div className="max-w-6xl mx-auto">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Leads Pipeline</h1>
        <p className="text-gray-400">View and manage automated outreach prospects.</p>
      </header>
      
      <LeadsTable />
    </div>
  );
}
