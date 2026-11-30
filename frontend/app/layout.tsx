import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";
export const metadata:Metadata={title:"Fountain | Workspace",description:"A hiring operations platform for job intake, candidate tracking, interview coordination, offers, and onboarding."};
export default function RootLayout({children}:Readonly<{children:ReactNode}>){return <html lang="en"><body>{children}</body></html>}
