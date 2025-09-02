File integrity checker

A file integrity checker works by creating baseline hashes or checksums of files when they are in a known good state. These hashes are unique digital fingerprints of the file contents. Later, the tool periodically recalculates the hash of those files and compares them with the baseline. If the hashes differ, it indicates the file has been modified, either due to legitimate updates or potentially malicious tampering.

Project overview

This File Integrity Checker is a Python-based tool that monitors the integrity of files within a chosen directory by computing and comparing cryptographic hash values. Utilizing the secure SHA256 hashing algorithm through Python’s hashlib library, the tool detects unauthorized or accidental changes and provides peace of mind for file security. Key features include manifest creation and verification, detection of file additions, deletions, and modifications, and detailed change logging with timestamps, file sizes, and last modified dates. Its command-line interface and robust logging make it easy to automate and integrate into wider security or compliance workflows.