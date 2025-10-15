# {{PROBLEM}} Class Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.


## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
# EXAMPLE

class MusicTracks():
    def __init__(self):

        pass

    def add_tracks(self, track)
      # Parameters:
        #   tracks: string 
        # Side effects:
        #   adds track to list
        pass 

    def list_tracks(self):
        # Parameters:
        #   none 
        # returns : list of all added tracks



## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._


# EXAMPLE

''''
given one track
adds to list of tracks 
''''
musictracks = MusicTracks()
musictracks.add_tracks("imagine")
musictracks.list_tracks() # => ["imagine"]



'''
given multiple tracks
adds to list of tracks
'''
musictracks = MusicTracks()
musictracks.add_tracks("imagine")
musictracks.add_tracks("single ladies")
musictracks.add_tracks("happy")
musictracks.list_tracks() # => ["imagine", "single ladies", "happy"]


'''
given no input 
returns empty list
'''
musictracks = MusicTracks()
musictracks.list_tracks() # => []



'''
given an empty track
raises error
'''
musictracks = MusicTracks()
musictracks.add_tracks("")
musictracks.list_tracks() # => "track title cannot be empty "


"""

```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
