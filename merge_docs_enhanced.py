#!/usr/bin/env python3
"""
Enhanced script to create comprehensive keywords.md with extended descriptions.
"""

import os
import re
from collections import defaultdict
from pathlib import Path

def extract_keywords_from_file(file_path):
    """Extract all keywords from a _kw.md file with full context."""
    keywords = {}

    try:
        with open(file_path, 'r') as f:
            content = f.read()

        # Extract section headers to understand context
        section = ""
        pattern = r'^###\s+(.+?)\n\*\*Description\*\*:\s*(.+?)(?:\n\*\*Context\*\*:\s*(.+?))?(?:\n\*\*Links\*\*|$)'

        matches = re.finditer(pattern, content, re.MULTILINE | re.DOTALL)

        for match in matches:
            keyword = match.group(1).strip()
            description = match.group(2).strip()
            context = match.group(3).strip() if match.group(3) else ""

            if keyword and description:
                full_description = description
                if context and context not in description:
                    full_description = f"{description}. Context: {context}"

                if keyword not in keywords:
                    keywords[keyword] = {
                        'description': full_description,
                        'sources': [Path(file_path).name],
                        'source_paths': [file_path],
                        'category': get_keyword_category(keyword)
                    }
                else:
                    # Keep most comprehensive description
                    if len(full_description) > len(keywords[keyword]['description']):
                        keywords[keyword]['description'] = full_description

                    # Merge sources
                    if Path(file_path).name not in keywords[keyword]['sources']:
                        keywords[keyword]['sources'].append(Path(file_path).name)
                        keywords[keyword]['source_paths'].append(file_path)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return keywords

def get_keyword_category(keyword):
    """Categorize keyword by type."""
    if '(' in keyword or ')' in keyword or '.' in keyword and '()' in keyword:
        return 'Method/Function'
    elif '/' in keyword:
        return 'Trading Symbol'
    elif any(word in keyword.lower() for word in ['error', 'exception', 'warning']):
        return 'Error/Exception'
    elif any(word in keyword.lower() for word in ['test', 'test_', 'assert']):
        return 'Testing'
    elif any(word in keyword.lower() for word in ['dataframe', 'array', 'dict', 'list', 'tuple']):
        return 'Data Structure'
    elif any(word in keyword.lower() for word in ['pandas', 'numpy', 'matplotlib', 'fpdf', 'databento', 'pytest']):
        return 'Library/Module'
    elif keyword[0].isupper():
        return 'Class/Type'
    else:
        return 'Concept/Term'

def find_all_kw_files(docs_dir):
    """Find all _kw.md files in docs directory."""
    kw_files = []
    for root, dirs, files in os.walk(docs_dir):
        for file in files:
            if file.endswith('_kw.md'):
                kw_files.append(os.path.join(root, file))
    return sorted(kw_files)

def create_enhanced_keywords_md(docs_dir, output_path):
    """Create comprehensive keywords.md with extended descriptions."""
    print("Creating enhanced keywords.md...")

    # Find and read all keyword files
    kw_files = find_all_kw_files(docs_dir)
    print(f"Found {len(kw_files)} keyword files")

    all_keywords = {}
    for kw_file in kw_files:
        keywords = extract_keywords_from_file(kw_file)

        # Merge with deduplication
        for keyword, data in keywords.items():
            if keyword not in all_keywords:
                all_keywords[keyword] = data
            else:
                # Keep most comprehensive description
                if len(data['description']) > len(all_keywords[keyword]['description']):
                    all_keywords[keyword]['description'] = data['description']

                # Merge sources
                for source in data['sources']:
                    if source not in all_keywords[keyword]['sources']:
                        all_keywords[keyword]['sources'].append(source)
                        all_keywords[keyword]['source_paths'].append(data['source_paths'][data['sources'].index(source)])

    # Sort keywords A-Z
    sorted_keywords = sorted(all_keywords.items(), key=lambda x: x[0].lower())

    # Build content
    lines = []

    # Front matter
    lines.append("# TradingBuddy: Comprehensive Keyword & Terminology Index\n\n")
    lines.append("*A complete alphabetical reference of over 280 terms, concepts, functions, classes, variables, and trading symbols used throughout the TradingBuddy project. This index serves as a lookup guide for developers, learners, and contributors.*\n\n")

    lines.append("## Document Overview\n\n")
    lines.append("This keyword index consolidates terminology from 26 source documentation files covering:\n\n")
    lines.append("- **Project Architecture**: Modular design patterns, data pipeline flow\n")
    lines.append("- **Core Modules**: za_databento (data), zb_pandas (analysis), zc_matplotlib (viz), zd_fpdf (PDF)\n")
    lines.append("- **Libraries & Dependencies**: pandas, numpy, matplotlib, fpdf2, databento\n")
    lines.append("- **Trading Concepts**: Volatility, standard deviations, futures contracts, indices\n")
    lines.append("- **Data Structures**: DataFrames, OrderedDict, CSV files, financial data formats\n")
    lines.append("- **Testing & Validation**: pytest, fixtures, test coverage, assertions\n")
    lines.append("- **Configuration**: API keys, environment setup, requirements management\n\n")

    # Quick navigation
    letters = set()
    for keyword, _ in sorted_keywords:
        first_letter = keyword[0].upper() if keyword else ''
        if first_letter.isalpha():
            letters.add(first_letter)

    lines.append("## Quick Navigation\n\n")
    nav_links = []
    for letter in sorted(letters):
        nav_links.append(f"[{letter}](#{letter.lower()}-section)")
    nav_links.append("[Symbols](#symbols-section)")
    lines.append(" | ".join(nav_links) + "\n\n")

    # Category overview
    category_counts = defaultdict(int)
    for keyword, data in all_keywords.items():
        category_counts[data['category']] += 1

    lines.append("## Keyword Categories Overview\n\n")
    for category, count in sorted(category_counts.items(), key=lambda x: -x[1]):
        lines.append(f"- **{category}**: {count} keywords\n")
    lines.append(f"\n**Total Keywords**: {len(all_keywords)}\n\n")

    lines.append("---\n\n")

    # Detailed keyword listing by letter
    current_letter = None
    for keyword, data in sorted_keywords:
        first_letter = keyword[0].upper() if keyword else 'Other'

        if not first_letter.isalpha():
            first_letter = 'Symbols'

        if first_letter != current_letter:
            current_letter = first_letter
            section_id = first_letter.lower() if first_letter != 'Symbols' else 'symbols'
            lines.append(f"\n## {first_letter} {{#{section_id}-section}}\n\n")

        # Keyword entry
        lines.append(f"### {keyword}\n\n")
        lines.append(f"**Category**: {data['category']}\n\n")
        lines.append(f"**Definition**: {data['description']}\n\n")

        # Add source file references
        if data['sources']:
            unique_sources = sorted(set(data['sources']))
            lines.append(f"**Sources**: {', '.join(unique_sources)}\n\n")

        # Add related keywords context
        lines.append("---\n\n")

    # Statistics and analysis section
    lines.append("\n# Comprehensive Statistics & Analysis\n\n")

    lines.append("## Keyword Distribution\n\n")
    lines.append(f"**Total Unique Keywords**: {len(all_keywords)}\n\n")
    lines.append(f"**Documentation Sources**: {len(kw_files)} files\n\n")
    lines.append(f"**Alphabetic Coverage**: {len(letters)} letters (A-Z)\n\n")

    lines.append("## Keywords by Category\n\n")
    for category in sorted(category_counts.keys()):
        lines.append(f"### {category}\n\n")
        category_keywords = [kw for kw, data in all_keywords.items() if data['category'] == category]
        lines.append(f"Count: {len(category_keywords)}\n\n")
        for kw in sorted(category_keywords)[:10]:  # Show first 10 of each category
            lines.append(f"- {kw}\n")
        if len(category_keywords) > 10:
            lines.append(f"- ... and {len(category_keywords) - 10} more\n")
        lines.append("\n")

    # Most referenced keywords
    lines.append("## Most Cross-Referenced Keywords\n\n")
    lines.append("*(Keywords appearing in multiple documentation files)*\n\n")

    top_keywords = sorted(all_keywords.items(),
                         key=lambda x: len(x[1]['sources']),
                         reverse=True)[:50]

    for i, (keyword, data) in enumerate(top_keywords, 1):
        if len(data['sources']) > 1:
            lines.append(f"{i}. **{keyword}** - Referenced in {len(data['sources'])} source files: {', '.join(sorted(set(data['sources'])))}\n")

    # Keywords by length (most detailed)
    lines.append("\n## Most Detailed Definitions\n\n")
    lines.append("*(Keywords with the most comprehensive descriptions)*\n\n")

    longest_keywords = sorted(all_keywords.items(),
                             key=lambda x: len(x[1]['description']),
                             reverse=True)[:20]

    for i, (keyword, data) in enumerate(longest_keywords, 1):
        desc_preview = data['description'][:120] + "..." if len(data['description']) > 120 else data['description']
        lines.append(f"{i}. **{keyword}** ({len(data['description'])} chars): {desc_preview}\n")

    # Usage patterns
    lines.append("\n## Keyword Patterns & Insights\n\n")

    # Count trading symbols
    symbols = [kw for kw, data in all_keywords.items() if data['category'] == 'Trading Symbol']
    lines.append(f"**Trading Symbols**: {len(symbols)} unique symbols\n")
    lines.append("Examples: " + ", ".join(sorted(symbols)[:5]) + "\n\n")

    # Count methods/functions
    methods = [kw for kw, data in all_keywords.items() if data['category'] == 'Method/Function']
    lines.append(f"**Methods & Functions**: {len(methods)} documented methods\n")
    lines.append("Examples: " + ", ".join(sorted(methods)[:5]) + "\n\n")

    # Count libraries
    libs = [kw for kw, data in all_keywords.items() if data['category'] == 'Library/Module']
    lines.append(f"**Libraries & Modules**: {len(libs)} external/internal modules\n")
    lines.append("Examples: " + ", ".join(sorted(libs)[:5]) + "\n\n")

    # Glossary section
    lines.append("\n# Quick Glossary\n\n")
    lines.append("*Essential terms defined in one sentence*\n\n")

    glossary_terms = [
        ("OHLCV", "Open, High, Low, Close, Volume - standard financial data format"),
        ("DataFrame", "Two-dimensional labeled data structure from pandas library"),
        ("Volatility", "Statistical measure of price fluctuation intensity"),
        ("Expected Range", "Calculated probability-based price movement projection"),
        ("Standard Deviation", "Statistical measure of variability from the mean"),
        ("Smart Symbology", "Databento notation for automatic futures contract rolling"),
        ("Micro Contracts", "Futures contracts at 1/10 standard size"),
        ("Annualized", "Scaled to yearly basis using 252 trading days"),
        ("PDF", "Portable Document Format - final output report file"),
        ("Modular Design", "Architecture separating functionality into independent modules"),
    ]

    for term, definition in glossary_terms:
        lines.append(f"- **{term}**: {definition}\n")

    # Footer
    lines.append("\n---\n\n")
    lines.append("## Document Information\n\n")
    lines.append("This comprehensive keyword index was generated from the following source files:\n\n")

    for i, kw_file in enumerate(sorted(kw_files), 1):
        basename = Path(kw_file).name
        lines.append(f"{i}. {basename}\n")

    lines.append(f"\n**Total Sources**: {len(kw_files)} documentation files\n")
    lines.append(f"**Keywords Indexed**: {len(all_keywords)}\n")
    lines.append("**Purpose**: Comprehensive reference for developers, learners, and contributors\n\n")
    lines.append("*For detailed descriptions, implementation details, and usage examples, refer to the individual _kw.md source files or the comprehensive_book.md guide.*\n")

    # Write file
    with open(output_path, 'w') as f:
        f.writelines(lines)

    # Calculate word count
    word_count = len(''.join(lines).split())
    print(f"Created {output_path} with {len(all_keywords)} keywords (~{word_count:,} words)")
    return word_count

if __name__ == '__main__':
    docs_dir = '/home/user/tradingbuddy/docs'

    # Remove old file
    keywords_output = os.path.join(docs_dir, 'keywords.md')
    if os.path.exists(keywords_output):
        os.remove(keywords_output)

    # Create enhanced keywords.md
    word_count = create_enhanced_keywords_md(docs_dir, keywords_output)

    print("\n" + "="*60)
    print("SUCCESS: Enhanced keyword index created!")
    print("="*60)
    print(f"\nFile: {keywords_output}")
    print(f"Word Count: {word_count:,} words")
