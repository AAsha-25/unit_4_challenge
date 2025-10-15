class MusicTracks():
    def __init__(self):
        self.tracks = []
        

    def add_tracks(self, track):
        # Parameters:
        #   tracks: string 
        # Side effects:
        #   adds track to list
        self.tracks.append(track)

    def list_tracks(self):
        # Parameters:
        #   none 
        # returns : list of all added tracks
        return self.tracks