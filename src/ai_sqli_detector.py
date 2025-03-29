import argparse
import re
import os
import sys

# Try to import openai, but handle missing dependency gracefully
try:
    import openai
except ImportError:
    openai = None

def check_heuristic(query: str) -> bool:
    """
    Returns True if the query matches common SQL injection patterns.
    """
    patterns = [
        r"(?i)\bUNION\b\s+\bSELECT\b",
        r"(?i)\bOR\b\s+\d+=\d+",
        r"(?i)--\s*$",
        r"(?i)\bDROP\b\s+\bTABLE\b",
        r"(?i);\s*\bEXEC\b"
    ]
    for pattern in patterns:
        if re.search(pattern, query):
            return True
    return False

def deep_scan_query(query: str) -> str:
    """
    Uses OpenAI to analyze the query semantically.
    """
    if not openai:
        return "OpenAI library not installed. Deep scan skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Deep scan skipped."

    openai.api_key = api_key

    prompt = f"Analyze the following input string to determine if it contains a SQL injection attack. Answer with 'SAFE' or 'MALICIOUS', followed by a brief explanation.\n\nInput: {query}"
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a cybersecurity expert analyzing SQL queries."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=50
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error communicating with OpenAI: {e}"

def analyze_query(query: str, deep: bool):
    print(f"\nAnalyzing Query: {query}")
    
    is_suspicious = check_heuristic(query)
    print(f"Heuristic Scan: {'[WARNING] Suspicious' if is_suspicious else '[OK] Clean'}")
    
    if is_suspicious or deep:
        print("Deep Scan (AI Analysis):")
        result = deep_scan_query(query)
        print(f" -> {result}")

def main():
    print("--- AI SQL Injection Detector (White-Hat Educational Tool) ---\n")
    parser = argparse.ArgumentParser(description="AI-powered SQL Injection Detector")
    parser.add_argument("--query", type=str, help="Single query string to check")
    parser.add_argument("--log", type=str, help="Path to log file for scanning multiple queries")
    parser.add_argument("--deep", action="store_true", help="Force deep AI scan on all queries (can be slow/costly)")
    args = parser.parse_args()

    if args.query:
        analyze_query(args.query, args.deep)
    elif args.log:
        if not os.path.exists(args.log):
            print(f"Error: Log file {args.log} not found.")
            sys.exit(1)
        with open(args.log, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    analyze_query(line, args.deep)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
