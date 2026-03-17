from fastmcp import FastMCP
import os
import psutil

# Create an MCP server
mcp = FastMCP("Local Metrics & Files")

@mcp.tool()
def list_files(path: str = ".") -> str:
    """
    List all files and directories in the specified path.
    
    :param path: The directory path to list (defaults to current directory).
    """
    try:
        # Expand user path (e.g., ~)
        expanded_path = os.path.expanduser(path)
        if not os.path.exists(expanded_path):
            return f"Error: Path '{path}' does not exist."
            
        items = os.listdir(expanded_path)
        if not items:
            return f"Directory '{path}' is empty."
            
        # Distinguish between files and directories
        result = []
        for item in items:
            full_path = os.path.join(expanded_path, item)
            suffix = "/" if os.path.isdir(full_path) else ""
            result.append(f"{item}{suffix}")
            
        return "\n".join(result)
    except Exception as e:
        return f"Error listing files: {str(e)}"

@mcp.tool()
def get_system_metrics() -> str:
    """
    Get current system CPU and RAM usage metrics.
    """
    try:
        # Get CPU usage (1 second interval for accuracy)
        cpu_usage = psutil.cpu_percent(interval=1)
        
        # Get RAM usage
        memory = psutil.virtual_memory()
        
        total_gb = round(memory.total / (1024**3), 2)
        used_gb = round(memory.used / (1024**3), 2)
        
        return (
            f"System Metrics:\n"
            f"- CPU Usage: {cpu_usage}%\n"
            f"- RAM Usage: {memory.percent}% ({used_gb}GB / {total_gb}GB)"
        )
    except Exception as e:
        return f"Error fetching metrics: {str(e)}"

if __name__ == "__main__":
    # Run the server using stdio
    mcp.run()
