'use client';

import React, { useEffect, useState } from 'react';
import SearchHero from '@/components/SearchHero';
import JobCard from '@/components/JobCard';
import { FaChevronRight, FaBuilding } from 'react-icons/fa';
import Link from 'next/link';

interface Job {
  id: string;
  title: string;
  company: string;
  location: string;
  type: string;
  level: string;
  salary?: string;
  logo?: string;
  daysLeft?: number;
}

export default function Home() {
  const [featuredJobs, setFeaturedJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Mock data - Replace with actual API call
    const mockJobs: Job[] = [
      {
        id: '1',
        title: 'Senior React Developer',
        company: 'TechVerse Hive Pvt. Ltd',
        location: 'Kathmandu',
        type: 'Full Time',
        level: 'Mid Level',
        salary: 'Rs. 60K-80K',
        daysLeft: 10,
      },
      {
        id: '2',
        title: 'Marketing Officer',
        company: 'Aussie International Education',
        location: 'Putalisadak',
        type: 'Full Time',
        level: 'Entry Level',
        daysLeft: 8,
      },
      {
        id: '3',
        title: 'Counselor',
        company: 'GC International Group',
        location: 'Kathmandu',
        type: 'Full Time',
        level: 'Junior Level',
        salary: 'Rs. 25K-30K',
        daysLeft: 5,
      },
      {
        id: '4',
        title: 'Flutter Developer',
        company: 'Scodus Innovations',
        location: 'Gairidhara',
        type: 'Full Time',
        level: 'Mid Level',
        salary: 'Rs. 60K-80K',
        daysLeft: 12,
      },
      {
        id: '5',
        title: 'Finance Manager',
        company: 'Classic Tech Pvt. Ltd',
        location: 'New Baneshwor',
        type: 'Full Time',
        level: 'Senior Level',
        salary: 'Rs. 60K-80K',
        daysLeft: 7,
      },
      {
        id: '6',
        title: 'Sales Executive',
        company: 'Logicra Innovations',
        location: 'Seti-Opi Marg',
        type: 'Full Time',
        level: 'Junior Level',
        salary: 'Rs. 15K-20K',
        daysLeft: 6,
      },
    ];

    setFeaturedJobs(mockJobs);
    setLoading(false);
  }, []);

  const topCompanies = [
    { id: 1, name: 'TechVerse Hive', logo: '🏢', jobs: 5 },
    { id: 2, name: 'Aussie International', logo: '🏢', jobs: 3 },
    { id: 3, name: 'Classic Tech', logo: '🏢', jobs: 8 },
    { id: 4, name: 'Innovative Infinity', logo: '🏢', jobs: 12 },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section with Search */}
      <SearchHero />

      {/* Featured Jobs Section */}
      <section className="py-16 md:py-24 bg-secondary-50">
        <div className="container-max">
          <div className="flex items-center justify-between mb-12">
            <div>
              <h2 className="text-3xl md:text-4xl font-bold text-secondary-900 mb-2">
                Featured Jobs
              </h2>
              <p className="text-secondary-600">
                Handpicked opportunities from top employers
              </p>
            </div>
            <Link 
              href="/jobs"
              className="hidden md:flex items-center gap-2 text-primary-600 font-semibold hover:text-primary-700 transition-colors"
            >
              View All <FaChevronRight className="w-4 h-4" />
            </Link>
          </div>

          {/* Jobs Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
            {loading ? (
              Array(6).fill(null).map((_, i) => (
                <div key={i} className="bg-secondary-200 rounded-lg h-64 animate-pulse"></div>
              ))
            ) : (
              featuredJobs.map((job) => (
                <JobCard key={job.id} {...job} featured />
              ))
            )}
          </div>

          <div className="text-center md:hidden">
            <Link 
              href="/jobs"
              className="inline-flex items-center gap-2 px-6 py-3 bg-primary-600 text-white font-semibold rounded-lg hover:bg-primary-700 transition-colors"
            >
              View All Jobs <FaChevronRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </section>

      {/* Top Companies Section */}
      <section className="py-16 md:py-24">
        <div className="container-max">
          <div className="mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-secondary-900 mb-2">
              Actively Recruiting Companies
            </h2>
            <p className="text-secondary-600">
              Top employers hiring right now
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {topCompanies.map((company) => (
              <Link
                key={company.id}
                href={`/company/${company.name.toLowerCase().replace(/\s+/g, '-')}`}
                className="card p-8 text-center hover:shadow-elevation-3 transition-all duration-200 group"
              >
                <div className="text-5xl mb-4 group-hover:scale-110 transition-transform duration-200">
                  {company.logo}
                </div>
                <h3 className="font-bold text-secondary-900 mb-1 group-hover:text-primary-600 transition-colors">
                  {company.name}
                </h3>
                <p className="text-secondary-600 text-sm">
                  {company.jobs} open positions
                </p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* Why Choose Section */}
      <section className="py-16 md:py-24 bg-secondary-50">
        <div className="container-max">
          <div className="mb-12">
            <h2 className="text-3xl md:text-4xl font-bold text-secondary-900 mb-2">
              Why Choose FindMe?
            </h2>
            <p className="text-secondary-600">
              Your trusted job portal in Nepal
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                ✓
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Verified Jobs
              </h3>
              <p className="text-secondary-600 text-sm">
                All job listings are verified and come from trusted employers.
              </p>
            </div>

            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                🎯
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Advanced Filters
              </h3>
              <p className="text-secondary-600 text-sm">
                Filter jobs by location, salary, experience level, and more.
              </p>
            </div>

            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                📱
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Mobile App
              </h3>
              <p className="text-secondary-600 text-sm">
                Apply on the go with our iOS and Android mobile apps.
              </p>
            </div>

            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                🔔
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Job Alerts
              </h3>
              <p className="text-secondary-600 text-sm">
                Get real-time notifications for jobs matching your profile.
              </p>
            </div>

            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                📚
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Training Programs
              </h3>
              <p className="text-secondary-600 text-sm">
                Enhance your skills with our professional training courses.
              </p>
            </div>

            <div className="bg-white rounded-lg p-8 shadow-elevation-1 hover:shadow-elevation-2 transition-shadow">
              <div className="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mb-4 text-primary-600 text-2xl">
                💼
              </div>
              <h3 className="text-lg font-bold text-secondary-900 mb-3">
                Career Support
              </h3>
              <p className="text-secondary-600 text-sm">
                Get expert guidance and career tips from industry professionals.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-16 md:py-24 bg-gradient-to-r from-primary-600 to-primary-800 text-white">
        <div className="container-max text-center">
          <h2 className="text-3xl md:text-4xl font-bold mb-4">
            Ready to Find Your Dream Job?
          </h2>
          <p className="text-lg text-primary-100 mb-8 max-w-2xl mx-auto">
            Join thousands of job seekers who have found their perfect job on FindMe.
          </p>
          <Link 
            href="/jobs"
            className="inline-flex items-center gap-2 px-8 py-4 bg-white text-primary-600 font-bold rounded-lg hover:bg-primary-50 transition-colors"
          >
            Search Jobs Now <FaChevronRight className="w-5 h-5" />
          </Link>
        </div>
      </section>
    </div>
  );
}
