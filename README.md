# OS Simulator

A comprehensive Operating System Simulator built with Flask that visualizes and simulates various CPU scheduling, memory management, virtual memory, and disk scheduling algorithms.

## Features

- **CPU Scheduling Algorithms**: FCFS, SJF, Priority, Round Robin, HRRN, Multilevel Queue, Multilevel Feedback Queue
- **Memory Management**: First Fit, Best Fit, Next Fit, Worst Fit, MVT with/without Compaction
- **Virtual Memory**: FIFO, Optimal, LRU page replacement algorithms
- **Disk Scheduling**: FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK

## Installation

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## Project Structure

- `algorithms/` - Implementation of various OS algorithms
- `routes/` - Flask route handlers
- `services/` - Business logic and algorithm execution
- `utils/` - Utility functions for visualization and metrics
- `static/` - CSS and JavaScript files
- `templates/` - HTML templates
- `tests/` - Test cases

## Technologies

- Flask (Web Framework)
- Matplotlib (Visualization)
- NumPy & Pandas (Data Processing)

## License

MIT License
