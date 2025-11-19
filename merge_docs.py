#!/usr/bin/env python3
"""
Script to merge all keyword and documentation files into comprehensive guides.
Creates keywords.md and comprehensive_book.md from all source documents.
"""

import os
import re
from collections import defaultdict, OrderedDict
from pathlib import Path

def extract_keywords_from_file(file_path):
    """Extract all keywords from a _kw.md file."""
    keywords = {}

    try:
        with open(file_path, 'r') as f:
            content = f.read()

        # Pattern to extract keywords in format: ### KEYWORD with description
        pattern = r'^###\s+(.+?)\n\*\*Description\*\*:\s*(.+?)(?:\n\*\*Context\*\*|$)'

        matches = re.finditer(pattern, content, re.MULTILINE)

        for match in matches:
            keyword = match.group(1).strip()
            description = match.group(2).strip()

            if keyword and description:
                if keyword not in keywords:
                    keywords[keyword] = {
                        'description': description,
                        'sources': [file_path],
                        'contexts': [description]
                    }
                else:
                    # If keyword already exists, track sources
                    keywords[keyword]['sources'].append(file_path)
                    if description not in keywords[keyword]['contexts']:
                        keywords[keyword]['contexts'].append(description)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return keywords

def find_all_kw_files(docs_dir):
    """Find all _kw.md files in docs directory."""
    kw_files = []
    for root, dirs, files in os.walk(docs_dir):
        for file in files:
            if file.endswith('_kw.md'):
                kw_files.append(os.path.join(root, file))
    return sorted(kw_files)

def extract_first_n_words(text, n=500):
    """Extract first N words from text."""
    words = text.split()
    return ' '.join(words[:n])

def find_all_docs_files(docs_dir):
    """Find all _docs.md files in docs directory."""
    docs_files = []
    for root, dirs, files in os.walk(docs_dir):
        for file in files:
            if file.endswith('_docs.md'):
                docs_files.append(os.path.join(root, file))
    return sorted(docs_files)

def get_file_category(file_path):
    """Determine category of documentation file."""
    basename = Path(file_path).name

    if 'test_' in basename:
        return 'Tests'
    elif 'static' in file_path:
        return 'Data & Visualizations'
    elif basename in ['app.py_docs.md', 'project.py_docs.md']:
        return 'Core Modules'
    elif basename in ['za_', 'zb_', 'zc_', 'zd_']:
        return 'Core Modules'
    elif 'requirements' in basename:
        return 'Configuration'
    elif 'README' in basename or 'gitignore' in basename:
        return 'Introduction'
    return 'Other'

def create_keywords_md(docs_dir, output_path):
    """Create comprehensive keywords.md file."""
    print("Creating keywords.md...")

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

    # Sort keywords A-Z
    sorted_keywords = sorted(all_keywords.items(), key=lambda x: x[0].lower())

    # Build content
    lines = []
    lines.append("# TradingBuddy: Comprehensive Keyword Index\n\n")
    lines.append("*Complete reference of all terms, concepts, functions, and variables used throughout the TradingBuddy project.*\n\n")

    # Table of Contents
    letters = set()
    for keyword, _ in sorted_keywords:
        first_letter = keyword[0].upper() if keyword else ''
        if first_letter.isalpha():
            letters.add(first_letter)

    lines.append("## Quick Navigation\n\n")
    for letter in sorted(letters):
        lines.append(f"[{letter}](#section-{letter}) | ")
    lines.append("\n\n")

    # Organize by letter
    current_letter = None
    for keyword, data in sorted_keywords:
        first_letter = keyword[0].upper() if keyword else 'Other'

        if not first_letter.isalpha():
            first_letter = 'Symbols'

        if first_letter != current_letter:
            current_letter = first_letter
            lines.append(f"\n## Section {first_letter} {{#{first_letter.lower()}-section}}\n\n")

        lines.append(f"### {keyword}\n\n")
        lines.append(f"**Definition**: {data['description']}\n\n")

        # Add source file references
        source_names = [Path(s).name for s in data['sources']]
        source_names = list(set(source_names))  # Deduplicate
        if source_names:
            lines.append(f"**Found in**: {', '.join(sorted(source_names))}\n\n")

    # Statistics section
    lines.append("\n---\n\n")
    lines.append("## Comprehensive Statistics\n\n")

    # Count by type
    type_counts = defaultdict(int)
    for keyword in all_keywords.keys():
        if any(char.isdigit() for char in keyword):
            type_counts['Numeric/Version Terms'] += 1
        elif '/' in keyword:
            type_counts['Symbols'] += 1
        elif '(' in keyword or ')' in keyword:
            type_counts['Methods/Functions'] += 1
        elif keyword[0].isupper() and '_' in keyword:
            type_counts['Class/Module Names'] += 1
        else:
            type_counts['Concepts/Terms'] += 1

    lines.append(f"### Overview Statistics\n\n")
    lines.append(f"- **Total Keywords**: {len(all_keywords)}\n")
    lines.append(f"- **Unique Documentation Sources**: {len(kw_files)}\n")
    lines.append(f"- **Alphabetic Sections**: {len(letters)}\n\n")

    lines.append("### Keywords by Type\n\n")
    for category, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        lines.append(f"- {category}: {count}\n")

    # Top terms
    lines.append("\n### Most Cross-Referenced Keywords\n\n")
    lines.append("*(Keywords referenced in multiple source files)*\n\n")
    top_keywords = sorted(all_keywords.items(),
                         key=lambda x: len(x[1]['sources']),
                         reverse=True)[:30]

    for i, (keyword, data) in enumerate(top_keywords, 1):
        if len(data['sources']) > 1:
            lines.append(f"{i}. **{keyword}**: {len(data['sources'])} source files\n")

    lines.append(f"\n---\n\n*Comprehensive Keyword Index generated from {len(kw_files)} documentation files*\n")

    # Write file
    with open(output_path, 'w') as f:
        f.writelines(lines)

    # Calculate word count
    word_count = len(''.join(lines).split())
    print(f"Created {output_path} with {len(all_keywords)} keywords (~{word_count:,} words)")

def create_comprehensive_book(docs_dir, output_path):
    """Create comprehensive_book.md combining all documentation."""
    print("Creating comprehensive_book.md...")

    lines = []

    # Title and introduction
    lines.append("# TradingBuddy: Comprehensive Project Documentation\n\n")
    lines.append("*A complete reference combining architecture, implementation details, testing strategies, and configuration guide.*\n\n")
    lines.append("**Generated**: Comprehensive guide merging all documentation files\n\n")

    lines.append("---\n\n")

    # Read root files first
    doc_file = os.path.join(docs_dir, 'doc.md')
    if os.path.exists(doc_file):
        print(f"Including {doc_file}")
        with open(doc_file, 'r') as f:
            doc_content = f.read()

        lines.append("# Part 1: Project Foundation & Architecture\n\n")
        lines.append(doc_content)
        lines.append("\n\n---\n\n")

    # Organize documentation files by category
    docs_files = find_all_docs_files(docs_dir)

    # Categorize files
    categories = defaultdict(list)
    for doc_file in docs_files:
        basename = Path(doc_file).name

        # Categorize
        if 'test_' in basename:
            categories['Testing Suite'].append(doc_file)
        elif 'README' in basename:
            categories['README'].append(doc_file)
        elif 'requirements' in basename:
            categories['Configuration & Dependencies'].append(doc_file)
        elif 'gitignore' in basename:
            categories['Configuration & Dependencies'].append(doc_file)
        elif any(x in basename for x in ['app.py', 'project.py']):
            categories['Orchestration Layer'].append(doc_file)
        elif 'za_databento' in basename:
            categories['Data Acquisition (za_databento)'].append(doc_file)
        elif 'zb_pandas' in basename:
            categories['Statistical Analysis (zb_pandas)'].append(doc_file)
        elif 'zc_matplotlib' in basename:
            categories['Visualization (zc_matplotlib)'].append(doc_file)
        elif 'zd_fpdf' in basename:
            categories['PDF Generation (zd_fpdf)'].append(doc_file)
        elif 'static' in doc_file and any(x in basename for x in ['.csv', 'chart', 'schema', 'distribution']):
            categories['Data Files & Outputs'].append(doc_file)
        else:
            categories['Additional Documentation'].append(doc_file)

    # Section order
    section_order = [
        'README',
        'Orchestration Layer',
        'Data Acquisition (za_databento)',
        'Statistical Analysis (zb_pandas)',
        'Visualization (zc_matplotlib)',
        'PDF Generation (zd_fpdf)',
        'Configuration & Dependencies',
        'Testing Suite',
        'Data Files & Outputs',
        'Additional Documentation'
    ]

    for section_num, section in enumerate(section_order, 2):
        if section not in categories or not categories[section]:
            continue

        lines.append(f"# Part {section_num}: {section}\n\n")

        for idx, doc_file in enumerate(sorted(categories[section]), 1):
            basename = Path(doc_file).name
            # Remove _docs.md extension for section title
            section_title = basename.replace('_docs.md', '').replace('_', ' ').title()

            lines.append(f"## {section_title}\n\n")
            lines.append(f"*Source: `{Path(doc_file).name}`*\n\n")

            try:
                with open(doc_file, 'r') as f:
                    content = f.read()

                # Include up to 2000 words (more comprehensive than 500)
                words = content.split()
                if len(words) > 2000:
                    summary = ' '.join(words[:2000])
                    summary += f"\n\n---\n\n*[Documentation continues... see full file {Path(doc_file).name} for complete {len(words):,} word documentation]*\n"
                else:
                    summary = content

                lines.append(summary)
                lines.append("\n\n---\n\n")

            except Exception as e:
                print(f"Error reading {doc_file}: {e}")
                lines.append(f"*Error reading documentation: {e}*\n\n---\n\n")

    # Append general navigation
    lines.append("\n---\n\n")
    lines.append("# Navigation & Index\n\n")
    lines.append("This comprehensive guide includes:\n\n")
    lines.append("1. **Project Foundation** - High-level architecture and design decisions\n")
    lines.append("2. **Orchestration Layer** - app.py and project.py entry points\n")
    lines.append("3. **Data Acquisition** - Databento API integration\n")
    lines.append("4. **Statistical Analysis** - pandas-based calculations\n")
    lines.append("5. **Visualization** - matplotlib chart generation\n")
    lines.append("6. **PDF Generation** - fpdf2 report assembly\n")
    lines.append("7. **Configuration** - Dependencies and environment setup\n")
    lines.append("8. **Testing** - Test suite documentation\n")
    lines.append("9. **Data Files** - CSV data and output artifacts\n\n")

    lines.append("For detailed keyword reference, see **keywords.md**\n\n")

    # Write file
    with open(output_path, 'w') as f:
        f.writelines(lines)

    # Get word count
    full_text = ''.join(lines)
    word_count = len(full_text.split())

    print(f"Created {output_path} with approximately {word_count:,} words")

if __name__ == '__main__':
    docs_dir = '/home/user/tradingbuddy/docs'

    # Create keywords.md
    keywords_output = os.path.join(docs_dir, 'keywords.md')
    create_keywords_md(docs_dir, keywords_output)

    # Create comprehensive_book.md
    book_output = os.path.join(docs_dir, 'comprehensive_book.md')
    create_comprehensive_book(docs_dir, book_output)

    print("\n" + "="*60)
    print("SUCCESS: Documentation generation complete!")
    print("="*60)
    print(f"\nCreated files:")
    print(f"  1. {keywords_output}")
    print(f"  2. {book_output}")
