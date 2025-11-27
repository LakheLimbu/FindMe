'use client';

import React, { useState } from 'react';
import { FaSearch, FaMapMarkerAlt } from 'react-icons/fa';

export default function SearchHero() {
  const [searchTerm, setSearchTerm] = useState('');
  const [location, setLocation] = useState('');

  const handleSearch = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const params = new URLSearchParams();
    if (searchTerm) params.append('q', searchTerm);
    if (location) params.append('location', location);
    if (typeof window !== 'undefined') {
      window.location.href = `/jobs?${params.toString()}`;
    }
  };

  return (
    <section className="bg-gradient-to-r from-primary-600 via-primary-700 to-primary-800 relative overflow-hidden py-20 md:py-32">
      {/* Background Decoration */}
      <div className="absolute inset-0 opacity-10">
        <div className="absolute top-10 left-10 w-72 h-72 bg-white rounded-full blur-3xl"></div>
        <div className="absolute bottom-10 right-10 w-72 h-72 bg-white rounded-full blur-3xl"></div>
      </div>

      <div className="container-max relative z-10">
        {/* Main Content */}
        <div className="max-w-3xl">
          <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold text-white mb-6 leading-tight">
            Find Your Dream Job In Nepal
          </h1>
          <p className="text-lg md:text-xl text-primary-100 mb-12 leading-relaxed">
            Explore thousands of verified job opportunities across Nepal. Connect with top employers and start your career journey today.
          </p>

          {/* Search Form */}
          <form onSubmit={handleSearch} className="flex flex-col md:flex-row gap-3 bg-white rounded-lg shadow-elevation-3 p-3 md:p-2 md:gap-2">
            {/* Job Search */}
            <div className="flex-1 flex items-center gap-3 px-4 py-3 md:py-2">
              <FaSearch className="w-5 h-5 text-secondary-400" />
              <input
                type="text"
                placeholder="Job title, keywords..."
                value={searchTerm}
                onChange={(e: React.ChangeEvent<HTMLInputElement>) => setSearchTerm(e.target.value)}
                className="w-full bg-transparent border-none outline-none text-secondary-800 placeholder-secondary-400"
              />
            </div>

            {/* Location Search */}
            <div className="flex-1 flex items-center gap-3 px-4 py-3 md:py-2 border-t md:border-t-0 md:border-l border-secondary-200">
              <FaMapMarkerAlt className="w-5 h-5 text-secondary-400" />
              <input
                type="text"
                placeholder="City, location..."
                value={location}
                onChange={(e: React.ChangeEvent<HTMLInputElement>) => setLocation(e.target.value)}
                className="w-full bg-transparent border-none outline-none text-secondary-800 placeholder-secondary-400"
              />
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              className="bg-primary-600 text-white font-semibold px-8 py-3 md:py-2 rounded-lg hover:bg-primary-700 transition-colors flex items-center justify-center gap-2"
            >
              <FaSearch className="w-4 h-4" />
              <span className="hidden sm:inline">Search</span>
            </button>
          </form>

          {/* Quick Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mt-12 text-white">
            <div>
              <div className="text-3xl font-bold mb-1">10K+</div>
              <p className="text-primary-100 text-sm">Active Jobs</p>
            </div>
            <div>
              <div className="text-3xl font-bold mb-1">200+</div>
              <p className="text-primary-100 text-sm">New Jobs Daily</p>
            </div>
            <div>
              <div className="text-3xl font-bold mb-1">10K+</div>
              <p className="text-primary-100 text-sm">Companies</p>
            </div>
            <div>
              <div className="text-3xl font-bold mb-1">1M+</div>
              <p className="text-primary-100 text-sm">Job Seekers</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
