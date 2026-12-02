"""MCP Local Tools Server for Open-LLM-VTuber.

Provides tools for opening local Windows applications and web browsing.
Run with: uv run mcp_local_tools.py
"""

import asyncio
import json
import os
import subprocess
import sys
import webbrowser
from typing import Any

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.types import Resource, Tool, TextContent
import mcp.types as types

server = Server("local-tools")


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available local tools."""
    return [
        types.Tool(
            name="open_app",
            description="Open a local Windows application by name (e.g., 'notepad', 'calculator', 'chrome', 'spotify', 'discord', 'steam').",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_name": {
                        "type": "string",
                        "description": "Name of the application to open.",
                    }
                },
                "required": ["app_name"],
            },
        ),
        types.Tool(
            name="search_google",
            description="Search Google in the default web browser.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query to look up on Google.",
                    }
                },
                "required": ["query"],
            },
        ),
        types.Tool(
            name="open_browser",
            description="Open a specific URL in the default web browser.",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "URL to open in the browser.",
                    }
                },
                "required": ["url"],
            },
        ),
    ]


@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict[str, Any] | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """Handle tool calls."""
    if arguments is None:
        arguments = {}

    if name == "open_app":
        app_name = arguments.get("app_name", "").strip().lower()
        if not app_name:
            return [types.TextContent(type="text", text="Error: No app name provided.")]

        # Common Windows app mappings
        app_map = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "calc": "calc.exe",
            "chrome": "chrome.exe",
            "google chrome": "chrome.exe",
            "edge": "msedge.exe",
            "microsoft edge": "msedge.exe",
            "firefox": "firefox.exe",
            "spotify": "spotify.exe",
            "discord": "discord.exe",
            "steam": "steam.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "powerpoint": "powerpnt.exe",
            "paint": "mspaint.exe",
            "cmd": "cmd.exe",
            "powershell": "powershell.exe",
            "task manager": "taskmgr.exe",
            "settings": "ms-settings:",
            "control panel": "control.exe",
        }

        target = app_map.get(app_name, app_name)

        try:
            if target.endswith(":"):
                # URI scheme (e.g., ms-settings:)
                os.startfile(target)
            else:
                subprocess.Popen(
                    [target],
                    shell=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
            return [
                types.TextContent(
                    type="text",
                    text=f"Successfully opened {app_name}.",
                )
            ]
        except FileNotFoundError:
            return [
                types.TextContent(
                    type="text",
                    text=f"Error: Could not find application '{app_name}'. Make sure it is installed.",
                )
            ]
        except Exception as e:
            return [
                types.TextContent(
                    type="text",
                    text=f"Error opening {app_name}: {str(e)}",
                )
            ]

    elif name == "search_google":
        query = arguments.get("query", "").strip()
        if not query:
            return [types.TextContent(type="text", text="Error: No search query provided.")]

        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return [
                types.TextContent(
                    type="text",
                    text=f"Searched Google for: {query}",
                )
            ]
        except Exception as e:
            return [
                types.TextContent(
                    type="text",
                    text=f"Error searching Google: {str(e)}",
                )
            ]

    elif name == "open_browser":
        url = arguments.get("url", "").strip()
        if not url:
            return [types.TextContent(type="text", text="Error: No URL provided.")]

        # Ensure URL has a scheme
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            webbrowser.open(url)
            return [
                types.TextContent(
                    type="text",
                    text=f"Opened {url} in the default browser.",
                )
            ]
        except Exception as e:
            return [
                types.TextContent(
                    type="text",
                    text=f"Error opening browser: {str(e)}",
                )
            ]

    return [types.TextContent(type="text", text=f"Error: Unknown tool '{name}'.")]


async def main():
    """Run the MCP server."""
    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="local-tools",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())
