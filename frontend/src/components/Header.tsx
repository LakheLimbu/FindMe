'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { FaSearch, FaBars, FaTimes } from 'react-icons/fa';

export default function Header() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 bg-white shadow-elevation-1">
      <div className="container-max">
        <div className="flex items-center justify-between h-20">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2 group">
            <div className="w-10 h-10 bg-gradient-to-br from-primary-600 to-primary-800 rounded-lg flex items-center justify-center text-white font-bold text-lg shadow-lg group-hover:shadow-elevation-2 transition-shadow">
              F
            </div>
            <div className="hidden sm:block">
              <h1 className="text-xl font-bold text-primary-600">FindMe</h1>
              <p className="text-xs text-secondary-600">Jobs in Nepal</p>
            </div>
          </Link>

          {/* Desktop Navigation */}
          <nav className="hidden md:flex items-center gap-8">
            <Link href="/jobs" className="text-secondary-700 hover:text-primary-600 font-medium transition-colors">
              Browse Jobs
            </Link>
            <Link href="/employers" className="text-secondary-700 hover:text-primary-600 font-medium transition-colors">
              For Employers
            </Link>
            <Link href="/trainings" className="text-secondary-700 hover:text-primary-600 font-medium transition-colors">
              Trainings
            </Link>
          </nav>

          {/* Actions */}
          <div className="hidden md:flex items-center gap-4">
            <button className="p-2.5 hover:bg-secondary-100 rounded-lg transition-colors">
              <FaSearch className="w-5 h-5 text-secondary-600" />
            </button>
            <Link href="/login" className="btn-secondary text-sm">
              Login
            </Link>
            <Link href="/register" className="btn-primary text-sm">
              Sign Up
            </Link>
          </div>

          {/* Mobile Menu Toggle */}
          <button 
            className="md:hidden p-2 hover:bg-secondary-100 rounded-lg"
            onClick={() => setIsMenuOpen(!isMenuOpen)}
          >
            {isMenuOpen ? (
              <FaTimes className="w-6 h-6" />
            ) : (
              <FaBars className="w-6 h-6" />
            )}
          </button>
        </div>

        {/* Mobile Navigation */}
        {isMenuOpen && (
          <nav className="md:hidden border-t border-secondary-100 py-4 space-y-3 pb-4">
            <Link href="/jobs" className="block px-4 py-2 hover:bg-secondary-50 rounded-lg">
              Browse Jobs
            </Link>
            <Link href="/employers" className="block px-4 py-2 hover:bg-secondary-50 rounded-lg">
              For Employers
            </Link>
            <Link href="/trainings" className="block px-4 py-2 hover:bg-secondary-50 rounded-lg">
              Trainings
            </Link>
            <div className="flex gap-2 pt-4 border-t border-secondary-100">
              <Link href="/login" className="flex-1 py-2 text-center border border-primary-600 text-primary-600 rounded-lg font-medium">
                Login
              </Link>
              <Link href="/register" className="flex-1 py-2 text-center bg-primary-600 text-white rounded-lg font-medium">
                Sign Up
              </Link>
            </div>
          </nav>
        )}
      </div>
    </header>
  );
}
