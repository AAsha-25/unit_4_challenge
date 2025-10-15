from lib.musictracks import *
'''
given one track
adds to list of tracks 
'''

def test_add_sing_track():
    musictracks = MusicTracks()
    musictracks.add_tracks("imagine")

    assert musictracks.tracks == ["imagine"]