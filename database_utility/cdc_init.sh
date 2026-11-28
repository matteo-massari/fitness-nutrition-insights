#!/bin/bash
# Crea i changefeed di CDC_cockroachdb.sql una sola volta,
# dopo che cockroachdb ha caricato init.sql e Kafka ha i topic.
sql() { /cockroach/cockroach sql --insecure --host=cockroachdb "$@"; }

echo "Attendo user_device_db..."
until sql -e "SELECT 1 FROM [SHOW CONSTRAINTS FROM user_device_db.public.sensor_status] WHERE constraint_type = 'FOREIGN KEY'" 2>/dev/null | grep -q 1; do
  sleep 2
done

# cockroachdb si riavvia una volta dopo gli script di init: riprova finché i changefeed esistono
while true; do
  n=$(sql --format=csv -e "SELECT count(*) FROM [SHOW CHANGEFEED JOBS] WHERE status IN ('running', 'paused', 'pending')" 2>/dev/null | tail -1)
  if [ -n "$n" ] && [ "$n" != "0" ]; then
    echo "Changefeed attivi: $n"
    exit 0
  fi
  [ "$n" = "0" ] && sql -f /init/CDC_cockroachdb.sql
  sleep 5
done
