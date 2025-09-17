# Instagram Account Creator Bot

## Overview

This project is an automated Instagram account creation bot built with Python and Playwright. The system focuses on stealth operations and anti-detection measures to bypass Instagram's automated creation protections. It includes a comprehensive user agent rotation system with 400+ real browser signatures, human-like behavioral patterns, and temporary email integration for account verification.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Architecture Pattern
The application follows a modular architecture with specialized components for different aspects of automated account creation:

**Bot Architecture**: The main bot classes (`InstagramBot`, `InstagramBotSilent`) handle the core account creation workflow using Playwright for browser automation. The silent version is optimized for headless operation and batch processing.

**Stealth System**: A sophisticated anti-detection framework (`user_agents_stealth.py`) implements multiple evasion techniques including user agent rotation, human-like delays, viewport simulation, and behavioral mimicry to avoid bot detection.

**Email Management**: The email manager (`email_manager.py`) integrates with Boomlify's temporary email API to handle account verification flows automatically.

**Proxy Management**: A proxy rotation system (`proxy_manager.py`) manages proxy downloading, storage, and rotation to distribute requests across different IP addresses.

**Telegram Integration**: A Telegram bot interface (`telegram_bot.py`) provides remote control and monitoring capabilities for the account creation process.

### Data Flow Architecture
The system follows a pipeline approach:
1. Stealth configuration selection (user agent, viewport, headers)
2. Temporary email creation
3. Browser session initialization with anti-detection measures
4. Instagram account creation workflow
5. Email verification handling
6. Session cleanup and result logging

### Anti-Detection Strategy
The architecture implements multiple layers of detection avoidance:
- **Identity Rotation**: 400+ real user agents from various browsers and platforms
- **Behavioral Simulation**: Human-like typing patterns, mouse movements, and timing delays
- **Browser Fingerprinting**: Custom viewport sizes, language settings, and timezone variations
- **Session Management**: Account creation limits and cooldown periods

### Error Handling and Resilience
The system includes comprehensive error handling for API failures, network timeouts, Instagram's anti-bot measures, and email verification issues. It implements retry mechanisms and graceful degradation strategies.

## External Dependencies

### Browser Automation
- **Playwright**: Primary browser automation framework for controlling Chromium instances
- **Faker**: Generates realistic user data (names, usernames, personal information) for account creation

### Email Services
- **Boomlify API**: Temporary email service for account verification
  - API Key: Hardcoded for email creation and inbox monitoring
  - Base URL: `https://v1.boomlify.com`

### Communication Platform
- **Telegram Bot API**: Remote control interface
  - Bot Token: Configured for user interaction and status reporting

### Proxy Services
- **Webshare.io**: Proxy provider integration for IP rotation
- **Local Proxy Storage**: JSON-based proxy management with usage tracking

### Python Libraries
- **requests**: HTTP client for API communications
- **json**: Data serialization for proxy storage and configuration
- **time/random**: Timing and randomization for human behavior simulation
- **string**: Password and username generation utilities
- **logging**: Application monitoring and debugging

### Infrastructure Requirements
- **File System**: Local storage for proxy data, logs, and configuration
- **Network Access**: Required for Instagram, email API, Telegram API, and proxy services