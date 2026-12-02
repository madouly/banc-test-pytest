#!/bin/bash
LOG="${LOG_CAPTEUR:-$HOME/banc/logs/allumage_capteur.log}"

case "$1" in
	start)
		echo "service demarre" >> "$LOG"
		;;
	stop)
		echo "service arrete" >> "$LOG"
		;;
	status)
		tail -n 1 "$LOG"
		;;
	*)
		echo "usage: allumage_capteur.sh start, stop ou status"
		exit 1
		;;
	esac
