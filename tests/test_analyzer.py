"""
Basic tests for CompanyAnalyzer
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from analyzers.company_analyzer import CompanyAnalyzer


def test_analyzer_initialization():
    """Test that analyzer can be initialized"""
    analyzer = CompanyAnalyzer()
    assert analyzer is not None


def test_basic_analysis():
    """Test basic analysis functionality"""
    analyzer = CompanyAnalyzer()
    result = analyzer.analyze("Test Company")

    assert 'name' in result
    assert 'trust_score' in result
    assert 'red_flags' in result
    assert 'positive_signals' in result
    assert 'insights' in result
    assert 'recommendation' in result


if __name__ == "__main__":
    print("Running basic tests...")
    test_analyzer_initialization()
    print("✓ Analyzer initialization test passed")

    test_basic_analysis()
    print("✓ Basic analysis test passed")

    print("\n✅ All tests passed!")
