"""
Process Monitor - Main Entry Point
==================================
Professional-grade process monitoring tool for detecting suspicious behavior.

This is the main entry point for the Process Monitor application.
It provides a command-line interface for viewing running processes
and their details.

Author: Mor
Version: 0.1.0 (MVP)
"""

# ============================================================================
# IMPORTS
# ============================================================================

# Standard library
import sys
from typing import List, Dict, Any

# Third-party packages
import psutil


# ============================================================================
# CONSTANTS
# ============================================================================

# Version information
VERSION = "0.1.0"
APP_NAME = "Process Monitor"

# Display settings
HEADER_SEPARATOR = "=" * 80
ROW_SEPARATOR = "-" * 80


# ============================================================================
# CORE FUNCTIONS - PROCESS LISTING
# ============================================================================

def get_running_processes() -> List[Dict[str, Any]]:
    """
    Retrieve a list of all currently running processes.
    
    Collects basic information about each running process including:
    PID, name, CPU usage, and memory usage.
    
    Returns:
        List[Dict[str, Any]]: List of dictionaries containing process information.
            Each dictionary contains:
            - pid (int): Process ID
            - name (str): Process name
            - cpu_percent (float): CPU usage percentage
            - memory_percent (float): Memory usage percentage
    
    Example:
        >>> processes = get_running_processes()
        >>> print(processes[0])
        {'pid': 1234, 'name': 'chrome.exe', 'cpu_percent': 2.5, 'memory_percent': 1.2}
    
    Note:
        This function may take a moment to execute as it samples CPU usage.
        Processes that have terminated during execution are skipped.
    """
    processes = []
    
    # Iterate through all running processes
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            # Get process information
            process_info = proc.info
            
            # Add to list
            processes.append({
                'pid': process_info['pid'],
                'name': process_info['name'],
                'cpu_percent': process_info['cpu_percent'],
                'memory_percent': process_info['memory_percent']
            })
        
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            # Skip processes that no longer exist or we can't access
            pass
    
    return processes


def display_processes(processes: List[Dict[str, Any]]) -> None:
    """
    Display process information in a formatted table.
    
    Presents process data in a clean, readable table format with
    columns for PID, Name, CPU%, and Memory%.
    
    Args:
        processes (List[Dict[str, Any]]): List of process dictionaries
            from get_running_processes()
    
    Example:
        >>> processes = get_running_processes()
        >>> display_processes(processes)
        ================================================================================
                                    RUNNING PROCESSES
        ================================================================================
        PID      | Process Name              | CPU %    | Memory %
        --------------------------------------------------------------------------------
        1234     | chrome.exe                | 2.50     | 1.20
        5678     | python.exe                | 0.10     | 0.50
        ...
    
    Note:
        Process names are truncated to 25 characters for display alignment.
    """
    # Print header
    print(HEADER_SEPARATOR)
    print(f"{APP_NAME.upper().center(80)}")
    print(f"Version {VERSION}".center(80))
    print(HEADER_SEPARATOR)
    print()
    print("RUNNING PROCESSES".center(80))
    print(HEADER_SEPARATOR)
    
    # Print table header
    print(f"{'PID':<8} | {'Process Name':<25} | {'CPU %':<8} | {'Memory %':<8}")
    print(ROW_SEPARATOR)
    
    # Print each process
    for proc in processes:
        # Truncate long process names
        name = proc['name'][:25]
        
        # Format and print row
        print(f"{proc['pid']:<8} | {name:<25} | {proc['cpu_percent']:<8.2f} | {proc['memory_percent']:<8.2f}")
    
    # Print footer
    print(HEADER_SEPARATOR)
    print(f"Total Processes: {len(processes)}")
    print(HEADER_SEPARATOR)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main() -> None:
    """
    Main application entry point.
    
    Orchestrates the process monitoring workflow:
    1. Display application header
    2. Retrieve running processes
    3. Display process information
    
    Returns:
        None
    
    Note:
        This function is called when the module is run directly.
    """
    try:
        # Get all running processes
        print("Fetching running processes...")
        print()
        processes = get_running_processes()
        
        # Display the processes
        display_processes(processes)
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\nProcess monitoring interrupted by user.")
        sys.exit(0)
    
    except Exception as e:
        # Handle unexpected errors
        print(f"\n Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()