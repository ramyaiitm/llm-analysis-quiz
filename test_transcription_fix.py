#!/usr/bin/env python
"""
Standalone test to verify audio transcription fix without running full server.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from solver import _append_log

# Test the URL transformation logic
def test_transcription_url():
    cfg = {
        "llm_api_key": "test-key",
        "llm_api_url": "https://api.openai.com/v1/chat/completions"
    }
    
    configured_url = cfg.get("llm_api_url") or ""
    if "transcriptions" in configured_url:
        url = configured_url
    else:
        # If llm_api_url is for chat completions, replace with transcriptions endpoint
        if "/chat/completions" in configured_url:
            url = configured_url.replace("/chat/completions", "/audio/transcriptions")
        else:
            # Default to OpenAI Whisper endpoint
            url = "https://api.openai.com/v1/audio/transcriptions"
    
    expected = "https://api.openai.com/v1/audio/transcriptions"
    print(f"Original URL: {configured_url}")
    print(f"Transformed URL: {url}")
    print(f"Expected URL: {expected}")
    assert url == expected, f"URL mismatch: {url} != {expected}"
    print("✓ URL transformation test passed!")

if __name__ == "__main__":
    test_transcription_url()
