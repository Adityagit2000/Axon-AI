import { NextResponse } from 'next/server';

export async function GET(request: Request) {
  // Mock auth endpoint
  // In production, configure Supabase Auth Helpers here
  return NextResponse.json({ status: "Auth endpoint configured" });
}
