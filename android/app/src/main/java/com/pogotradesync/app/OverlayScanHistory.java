package com.pogotradesync.app;

import java.text.SimpleDateFormat;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Locale;

/**
 * Lightweight bounded in-memory ring buffer storing the last 10 floating overlay scans
 * (IV / PvP / XXL / Catch) so trainers can quickly review recent Pokémon without leaving Pokémon GO.
 */
public final class OverlayScanHistory {

    public static final class Entry {
        public final String time;
        public final String mode;
        public final String summary;

        public Entry(String time, String mode, String summary) {
            this.time = time;
            this.mode = mode;
            this.summary = summary;
        }
    }

    private static final int MAX_ENTRIES = 10;
    private final ArrayDeque<Entry> entries = new ArrayDeque<>();

    public synchronized void record(String mode, String summary) {
        if (summary == null || summary.trim().isEmpty()) return;
        String clean = summary.trim();
        Entry first = entries.peekFirst();
        if (first != null && first.summary.equals(clean) && first.mode.equals(mode)) {
            return; // Avoid consecutive duplicate spam
        }
        String timeStr = new SimpleDateFormat("HH:mm", Locale.getDefault()).format(new Date());
        entries.addFirst(new Entry(timeStr, mode, clean));
        while (entries.size() > MAX_ENTRIES) {
            entries.removeLast();
        }
    }

    public synchronized List<Entry> getAll() {
        return new ArrayList<>(entries);
    }

    public synchronized int size() {
        return entries.size();
    }

    public synchronized void clear() {
        entries.clear();
    }
}
