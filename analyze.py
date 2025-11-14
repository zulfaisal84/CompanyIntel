#!/usr/bin/env python3
"""
CompanyIntel - Main Analysis Tool

Usage:
    python analyze.py "Company Name"
    python analyze.py --url "https://company-website.com"
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from analyzers.company_analyzer import CompanyAnalyzer
from utils.logger import setup_logger

def main():
    """Main entry point for CompanyIntel analysis"""

    logger = setup_logger()

    if len(sys.argv) < 2:
        print("Usage: python analyze.py 'Company Name'")
        print("Example: python analyze.py 'Axross Pte Ltd'")
        sys.exit(1)

    company_name = sys.argv[1]

    print(f"\n🔍 CompanyIntel - Analyzing: {company_name}\n")
    print("=" * 60)

    try:
        # Initialize analyzer
        analyzer = CompanyAnalyzer()

        # Run analysis
        result = analyzer.analyze(company_name)

        # Display results
        print("\n📊 ANALYSIS RESULTS")
        print("=" * 60)

        print(f"\n🏢 Company: {result.get('name', company_name)}")
        print(f"🎯 Trust Score: {result.get('trust_score', 'N/A')}/100")

        print("\n🚩 Red Flags Detected:")
        for flag in result.get('red_flags', []):
            print(f"  ❌ {flag}")

        print("\n✅ Positive Signals:")
        for signal in result.get('positive_signals', []):
            print(f"  ✓ {signal}")

        print("\n💡 Key Insights:")
        for insight in result.get('insights', []):
            print(f"  • {insight}")

        print("\n📝 Recommendation:")
        print(f"  {result.get('recommendation', 'Further research needed')}")

        print("\n" + "=" * 60)
        print("✅ Analysis complete!\n")

    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
