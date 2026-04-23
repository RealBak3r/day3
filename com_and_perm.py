from collections import Counter,defaultdict

plays = [
    {"track": "Blinding Lights",       "artist": "The Weeknd",    "duration_sec": 200, "genre": "pop",        "skipped": False},
    {"track": "Midnight City",         "artist": "M83",           "duration_sec": 244, "genre": "electronic", "skipped": False},
    {"track": "Blinding Lights",       "artist": "The Weeknd",    "duration_sec": 200, "genre": "pop",        "skipped": True},
    {"track": "Redbone",               "artist": "Childish Gambino","duration_sec": 326, "genre": "r&b",       "skipped": False},
    {"track": "Outside",               "artist": "M83",           "duration_sec": 245, "genre": "electronic", "skipped": False},
    {"track": "Blinding Lights",       "artist": "The Weeknd",    "duration_sec": 200, "genre": "pop",        "skipped": False},
    {"track": "Redbone",               "artist": "Childish Gambino","duration_sec": 326, "genre": "r&b",       "skipped": False},
    {"track": "Starboy",               "artist": "The Weeknd",    "duration_sec": 230, "genre": "pop",        "skipped": True},
    {"track": "Midnight City",         "artist": "M83",           "duration_sec": 244, "genre": "electronic", "skipped": False},
    {"track": "Sunflower",             "artist": "Post Malone",   "duration_sec": 158, "genre": "pop",        "skipped": False},
    {"track": "Blinding Lights",       "artist": "The Weeknd",    "duration_sec": 200, "genre": "pop",        "skipped": False},
    {"track": "Redbone",               "artist": "Childish Gambino","duration_sec": 326, "genre": "r&b",       "skipped": True},
    {"track": "Sunflower",             "artist": "Post Malone",   "duration_sec": 158, "genre": "pop",        "skipped": False},
    {"track": "Outside",               "artist": "M83",           "duration_sec": 245, "genre": "electronic", "skipped": True},
    {"track": "Starboy",               "artist": "The Weeknd",    "duration_sec": 230, "genre": "pop",        "skipped": False},
]

def analysing_music(datas: list[dict])-> dict:
    plays_per_track = Counter()
    plays_per_artist = Counter()
    total_listen_time_per_genre = defaultdict(list)
    song_duration = defaultdict(list)
    skipped_track = Counter()
    skipped_tracking = Counter()
    skip_rate = round(sum(play["skipped"] for play in plays) / len(plays) * 100, 1)

    for data in datas:
        plays_per_track[data["track"]] += 1
        plays_per_artist[data["artist"]] += 1
        total_listen_time_per_genre[data["genre"]].append(data["duration_sec"])
        song_duration[data["artist"]].append(data["duration_sec"])
        if data["skipped"]:
            skipped_track["track"] += 1
            skipped_tracking["skipped"] += 1
        else:
            skipped_tracking["NOT_skipped"] += 1
    
    avrg_song_per_singer = {
        singer: round(sum(song) / len(song), 2)
        for singer, song in song_duration.items()
    }
    #avrg_skipped_song = {
    #    stat: round(sum(count) / len(count), 2)
    #    for stat, count in skipped_tracking.items()
    #}
    sum_total_listen_time_per_genre = defaultdict(int)
    for genre, numbers in total_listen_time_per_genre.items():
        sum_total_listen_time_per_genre[genre] = sum(numbers)

    return {
        "plays_per_track": plays_per_track,
        "plays_per_artist": plays_per_artist,
        "top_3_tracks": plays_per_track.most_common(3),
        "total_listen_time_per_genre": sum_total_listen_time_per_genre,
        "avg_duration_per_artist": avrg_song_per_singer,
        "most_skipped_track": skipped_track
        }

def printing_result(result: dict)-> None:
    print(f"Plays Per Track: {dict(result["plays_per_track"])}")
    print(f"Plays Per Artist: {dict(result["plays_per_artist"])}")
    print(f"Top 3 Track: {result["top_3_tracks"]}")
    print(f"Total Listen Time Per Genre: {dict(result["total_listen_time_per_genre"])}")
    print(f"Average Song Duration Per Artist: {result["avg_duration_per_artist"]}")
    print(f"Most Skipped Track: {dict(result["most_skipped_track"])}")
    


def main():
    result = analysing_music(plays)
    printing_result(result)
    

if __name__ == "__main__":
    main()