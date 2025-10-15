from lib.musictracks import *
'''
given one track
adds to list of tracks 
'''

def test_add_sing_track():
    musictracks = MusicTracks()
    musictracks.add_tracks("imagine")

    assert musictracks.tracks == ["imagine"]

def test_add_one_track_to_list():
    musictracks = MusicTracks()
    musictracks.add_tracks("imagine")
    result = musictracks.list_tracks()

    assert result == ["imagine"]


def test_initialise_empty_list():
    musictracks = MusicTracks()
    result = musictracks.list_tracks()

    assert result == []

