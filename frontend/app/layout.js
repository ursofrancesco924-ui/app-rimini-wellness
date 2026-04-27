import { Outfit, Inter, Space_Mono } from "next/font/google";
import "./globals.css";

const outfit = Outfit({
  variable: "--font-outfit",
  subsets: ["latin"],
});

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
});

const spaceMono = Space_Mono({
  variable: "--font-space-mono",
  subsets: ["latin"],
  weight: ["400", "700"],
});

export const metadata = {
  title: "CleanOS - Oral Health & Performance Simulator",
  description: "Scopri come la tua salute orale influenza le tue performance sportive.",
};

export default function RootLayout({ children }) {
  return (
    <html
      lang="it"
      className={`${outfit.variable} ${inter.variable} ${spaceMono.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
