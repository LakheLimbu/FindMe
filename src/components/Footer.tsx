'use client';

import React from 'react';
import Link from 'next/link';
import { FaFacebook, FaLinkedin, FaInstagram, FaYoutube } from 'react-icons/fa';

export default function Footer() {
  return (
    <footer className="bg-secondary-900 text-secondary-100">
      <div className="container-max py-16">
        {/* Main Content */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-12">
          {/* About */}
          <div>
            <div className="flex items-center gap-2 mb-4">
              <div className="w-10 h-10 bg-primary-500 rounded-lg flex items-center justify-center text-white font-bold">
                F
              </div>
              <h3 className="text-lg font-bold">FindMe</h3>
            </div>
            <p className="text-secondary-400 text-sm leading-relaxed mb-4">
              FindMe is Nepal's trusted job portal connecting job seekers with top employers since 2014.
            </p>
            <div className="flex gap-4">
              <a href="#" className="text-secondary-400 hover:text-primary-500 transition-colors">
                <FaFacebook className="w-5 h-5" />
              </a>
              <a href="#" className="text-secondary-400 hover:text-primary-500 transition-colors">
                <FaLinkedin className="w-5 h-5" />
              </a>
              <a href="#" className="text-secondary-400 hover:text-primary-500 transition-colors">
                <FaInstagram className="w-5 h-5" />
              </a>
              <a href="#" className="text-secondary-400 hover:text-primary-500 transition-colors">
                <FaYoutube className="w-5 h-5" />
              </a>
            </div>
          </div>

          {/* For Job Seekers */}
          <div>
            <h4 className="text-white font-bold mb-6">For Job Seekers</h4>
            <ul className="space-y-3 text-sm">
              <li><Link href="/jobs" className="text-secondary-400 hover:text-white transition-colors">Job Listing</Link></li>
              <li><Link href="/jobs?type=full-time" className="text-secondary-400 hover:text-white transition-colors">Full Time Jobs</Link></li>
              <li><Link href="/jobs?type=part-time" className="text-secondary-400 hover:text-white transition-colors">Part Time Jobs</Link></li>
              <li><Link href="/trainings" className="text-secondary-400 hover:text-white transition-colors">Trainings</Link></li>
              <li><Link href="/blog" className="text-secondary-400 hover:text-white transition-colors">Career Tips</Link></li>
            </ul>
          </div>

          {/* For Employers */}
          <div>
            <h4 className="text-white font-bold mb-6">For Employers</h4>
            <ul className="space-y-3 text-sm">
              <li><Link href="/post-job" className="text-secondary-400 hover:text-white transition-colors">Post a Job</Link></li>
              <li><Link href="/recruitment" className="text-secondary-400 hover:text-white transition-colors">Recruitment Services</Link></li>
              <li><Link href="/pricing" className="text-secondary-400 hover:text-white transition-colors">Pricing</Link></li>
              <li><Link href="/contact" className="text-secondary-400 hover:text-white transition-colors">Contact Us</Link></li>
            </ul>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-white font-bold mb-6">Company</h4>
            <ul className="space-y-3 text-sm">
              <li><Link href="/about" className="text-secondary-400 hover:text-white transition-colors">About Us</Link></li>
              <li><Link href="/privacy" className="text-secondary-400 hover:text-white transition-colors">Privacy Policy</Link></li>
              <li><Link href="/terms" className="text-secondary-400 hover:text-white transition-colors">Terms & Conditions</Link></li>
              <li><Link href="/sitemap" className="text-secondary-400 hover:text-white transition-colors">Sitemap</Link></li>
            </ul>
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 md:grid-cols-5 gap-4 py-12 border-y border-secondary-800">
          <div className="text-center">
            <div className="text-2xl md:text-3xl font-bold text-primary-500 mb-1">10K+</div>
            <p className="text-secondary-400 text-sm">Active Jobs</p>
          </div>
          <div className="text-center">
            <div className="text-2xl md:text-3xl font-bold text-primary-500 mb-1">200+</div>
            <p className="text-secondary-400 text-sm">Jobs Daily</p>
          </div>
          <div className="text-center">
            <div className="text-2xl md:text-3xl font-bold text-primary-500 mb-1">10K+</div>
            <p className="text-secondary-400 text-sm">Companies</p>
          </div>
          <div className="text-center">
            <div className="text-2xl md:text-3xl font-bold text-primary-500 mb-1">1M+</div>
            <p className="text-secondary-400 text-sm">Job Seekers</p>
          </div>
          <div className="text-center">
            <div className="text-2xl md:text-3xl font-bold text-primary-500 mb-1">10+</div>
            <p className="text-secondary-400 text-sm">Years</p>
          </div>
        </div>

        {/* Bottom */}
        <div className="mt-12 pt-8 border-t border-secondary-800 flex flex-col md:flex-row items-center justify-between">
          <p className="text-secondary-400 text-sm">
            © 2025 FindMe Pvt. Ltd. All rights reserved.
          </p>
          <div className="flex gap-6 mt-4 md:mt-0 text-sm">
            <a href="#" className="text-secondary-400 hover:text-white transition-colors">Contact</a>
            <a href="#" className="text-secondary-400 hover:text-white transition-colors">Support</a>
            <a href="#" className="text-secondary-400 hover:text-white transition-colors">Report Issues</a>
          </div>
        </div>
      </div>
    </footer>
  );
}
