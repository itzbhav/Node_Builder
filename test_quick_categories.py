#!/usr/bin/env python3
"""
Quick test to check if Zoho Books categories are properly identified
"""

import os
import sys

sys.path.insert(0, 'backend')

# Set API key
# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

from services.improved_claude_extractor import ImprovedClaudeExtractor

# Just test category extraction
extractor = ImprovedClaudeExtractor()

# Get categories for Zoho Books
print("🔍 Getting Zoho Books categories...")
categories = extractor._get_platform_categories("Zoho Books")

print(f"\n✅ Found {len(categories)} categories for Zoho Books:")
for i, cat in enumerate(categories, 1):
    print(f"   {i}. {cat}")

# Expected: 20+ categories including:
# invoices, estimates, contacts, items, bills, expenses, 
# bankaccounts, customerpayments, reports, taxes, 
# purchaseorders, salesorders, creditnotes, journals, 
# chartofaccounts, projects, recurringinvoices, vendors, 
# timesheets, retainerinvoices, warehouses

if len(categories) >= 20:
    print(f"\n✅ SUCCESS! Found {len(categories)} categories (expected 20+)")
else:
    print(f"\n⚠️ Only found {len(categories)} categories (expected 20+)")