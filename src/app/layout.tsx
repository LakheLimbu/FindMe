import type { Metadata } from "next";
import { Inter, Poppins } from "next/font/google";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const poppins = Poppins({ 
  subsets: ["latin"], 
  weight: ["400", "500", "600", "700", "800"],
  variable: "--font-poppins" 
});

export const metadata: Metadata = {
  title: "FindMe - Jobs in Nepal | Find Your Dream Job",
  description: "Discover thousands of verified job opportunities across Nepal. Connect with top employers and advance your career today.",
  keywords: "jobs in Nepal, job portal, employment, career opportunities, Kathmandu jobs",
  openGraph: {
    title: "FindMe - Jobs in Nepal",
    description: "Find your dream job in Nepal",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} ${poppins.variable}`}>
      <body className="bg-white">
        <Header />
        <main>
          {children}
        </main>
        <Footer />
      </body>
    </html>
  );
}
