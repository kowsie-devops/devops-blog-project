#!/bin/bash
set -e

BACKUP_DIR="/home/ec2-user/blog-backups"
DATA_DIR="/home/ec2-user/blog-data"
DB_FILE="$DATA_DIR/blog.db"

TIMESTAMP=$(date +"%Y%m%d-%H%M%S")

# Verify database exists
if [ ! -f "$DB_FILE" ]; then
    echo "Database file not found: $DB_FILE"
    exit 1
fi

# Create backup directory
mkdir -p "$BACKUP_DIR"

# Create database backup
cp "$DB_FILE" "$BACKUP_DIR/blog-$TIMESTAMP.db"

echo "Database backup completed successfully."

# Retain only the latest 7 backups
ls -1t "$BACKUP_DIR"/blog-*.db 2>/dev/null | tail -n +8 | xargs -r rm -f

echo "Old backups cleaned up."
