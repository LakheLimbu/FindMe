'use client';

import React from 'react';
import { FaMapMarkerAlt, FaClock, FaMoneyBillWave, FaBriefcase, FaHeart } from 'react-icons/fa';
import Link from 'next/link';

interface JobCardProps {
  id: string;
  title: string;
  company: string;
  location: string;
  type: string;
  level: string;
  salary?: string;
  logo?: string;
  daysLeft?: number;
  featured?: boolean;
}

export default function JobCard({
  id,
  title,
  company,
  location,
  type,
  level,
  salary,
  logo,
  daysLeft,
  featured = false,
}: JobCardProps) {
  const [isSaved, setIsSaved] = React.useState(false);

  return (
    <div className={`card p-6 hover:shadow-elevation-3 transition-all duration-200 ${featured ? 'border-l-4 border-primary-600' : ''}`}>
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-start gap-4 flex-1">
          {logo && (
            <img 
              src={logo} 
              alt={company}
              className="w-14 h-14 rounded-lg object-cover border border-secondary-200"
            />
          )}
          <div className="flex-1">
            <h3 className="text-lg font-bold text-secondary-900 line-clamp-2 hover:text-primary-600 transition-colors">
              <Link href={`/jobs/${id}`}>
                {title}
              </Link>
            </h3>
            <p className="text-sm text-secondary-600 mt-1">
              <Link href={`/company/${company.toLowerCase().replace(/\s+/g, '-')}`} className="hover:text-primary-600 transition-colors">
                {company}
              </Link>
            </p>
          </div>
        </div>
        <button
          onClick={() => setIsSaved(!isSaved)}
          className={`p-2.5 rounded-lg transition-all ${isSaved ? 'bg-red-100 text-red-600' : 'bg-secondary-100 text-secondary-600 hover:bg-secondary-200'}`}
        >
          <FaHeart className="w-5 h-5" fill={isSaved ? 'currentColor' : 'none'} />
        </button>
      </div>

      {/* Meta Information */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-4 py-4 border-y border-secondary-100">
        {/* Location */}
        <div className="flex items-center gap-2">
          <FaMapMarkerAlt className="w-4 h-4 text-secondary-500 flex-shrink-0" />
          <span className="text-sm text-secondary-700 line-clamp-1">{location}</span>
        </div>

        {/* Job Type */}
        <div className="flex items-center gap-2">
          <FaBriefcase className="w-4 h-4 text-secondary-500 flex-shrink-0" />
          <span className="text-sm text-secondary-700">{type}</span>
        </div>

        {/* Level */}
        <div className="flex items-center gap-2">
          <FaClock className="w-4 h-4 text-secondary-500 flex-shrink-0" />
          <span className="text-sm text-secondary-700">{level}</span>
        </div>

        {/* Days Left */}
        {daysLeft && (
          <div className="flex items-center gap-2">
            <FaClock className="w-4 h-4 text-orange-500 flex-shrink-0" />
            <span className="text-sm text-orange-600 font-medium">{daysLeft} days left</span>
          </div>
        )}
      </div>

      {/* Salary & Actions */}
      <div className="flex items-center justify-between">
        {salary && (
          <div className="flex items-center gap-2">
            <FaMoneyBillWave className="w-4 h-4 text-green-600" />
            <span className="font-semibold text-secondary-800">{salary}</span>
          </div>
        )}
        <Link 
          href={`/jobs/${id}`}
          className="ml-auto px-4 py-2 bg-primary-600 text-white rounded-lg text-sm font-medium hover:bg-primary-700 transition-colors"
        >
          View Details
        </Link>
      </div>
    </div>
  );
}
