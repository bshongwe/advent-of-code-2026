# 🎄 Advent of Code 2026

Welcome to my Advent of Code 2026 solutions repository! This repo contains automated tooling and solutions for all 12 days of coding challenges.

## 📁 Repository Structure

```
advent-of-code-2025/
├── README.md                 # This file
├── generate_day.py          # Smart day generator script
├── auto_generate.sh         # Cron job wrapper script
├── auto_generate.log        # Automated generation logs
├── CRON_SETUP.md           # Cron job setup instructions
├── .gitignore              # Git ignore rules
└── day-X/                  # Daily challenge folders
    ├── solution.py         # Python solution (Part 1)
    ├── solution-part2.py   # Python solution (Part 2)
    ├── solution.rs         # Rust solution (Part 1)
    ├── solution-part2.rs   # Rust solution (Part 2)
    └── solution.csv        # Puzzle input data (gitignored)
```

## 🚀 Quick Start

### Install Python Dependencies
```bash
python3 -m pip install -r requirements.txt
```

### Generate Today's Files
```bash
python3 generate_day.py
```

### Generate Specific Day
```bash
python3 generate_day.py 15
```

### Update README Automation
```bash
# Fetch puzzle info and add Daily Log entry
python3 update_readme.py auto <day>

# Mark day as complete in Progress Tracker
python3 update_readme.py complete <day> <part>

# Manually add Daily Log entry
python3 update_readme.py add <day>
```

### Set Up Auto-Generation
```bash
# See CRON_SETUP.md for full instructions
crontab -e
# Add: 0 6 * 12 * /path/to/auto_generate.sh
```

## 🛠️ Features

- **📅 Date-Aware**: Automatically detects which day should be generated
- **⏰ Release Schedule**: Respects AoC release times (06:00 SAST)
- **🔄 Auto-Generation**: Cron job creates files when puzzles are released
- **🐍 🦀 Multi-Language**: Templates for both Python and Rust solutions
- **📝 Smart Logging**: All automation activities are logged
- **🔍 Missing Day Detection**: Finds and creates missing previous days

## 🏃 Running Solutions

### Python Solutions
```bash
cd day-X
python3 solution.py          # Part 1
python3 solution-part2.py    # Part 2
```

### Rust Solutions
```bash
cd day-X
rustc solution.rs && ./solution           # Part 1
rustc solution-part2.rs && ./solution-part2  # Part 2
```

### JavaScript Solutions
```bash
cd day-X
node solution.js             # Part 1
node solution-part2.js       # Part 2
```

## Daily Log

### Day 3 (Dec 3, 2026)
- **Challenge**: Foggy Forest
- **Part 1**: The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they ne...
- **Part 2**: [Enhanced version - update after completing]
- **Languages**: Python, Rust
- **Time to Solve**: [Your time here]
- **Difficulty**: ⭐⭐⭐☆☆



### Day 2 (Dec 2, 2026)
- **Challenge**: Fulminating Farmland
- **Part 1**: You ride the train to its first stop: a large farm surrounded by fields. The Elves explain that y...
- **Part 2**: [Enhanced version - update after completing]
- **Languages**: Python, Rust
- **Time to Solve**: [Your time here]
- **Difficulty**: ⭐⭐⭐☆☆



### Day 1 (Dec 1, 2026)
- **Challenge**: Dusty Shed
- **Part 1**: "So, you know how we've been having such bad weather?" The Elf's hat is almost blown off her head...
- **Part 2**: [Enhanced version - update after completing]
- **Languages**: Python, Rust
- **Time to Solve**: [Your time here]
- **Difficulty**: ⭐⭐⭐☆☆

## 📚 Resources

- [Advent of Code 2026](https://adventofcode.com/2026)
- [AoC Reddit Community](https://www.reddit.com/r/adventofcode/)
- [Python Documentation](https://docs.python.org/3/)
- [Rust Documentation](https://doc.rust-lang.org/)
- [JavaScript Documentation (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- [Node.js Documentation](https://nodejs.org/en/docs/)

---