class YouTubeChannel: 
    def __init__(self, name:str ="", video_count:int=0)->None:
        '''
        name: the channel title  
        video_count: number of videos uploaded to this channel  
        '''
        self._name = name
        self.__video_count = video_count
    def __str__(self) ->str:
        return f"Channel: {self._name}, Videos: {self.__video_count}"
    
    def get_name(self):
        return self._name
    def set_name(self, value):
            self._name = value
    def get_video_count(self):
        return self._YouTubeChannel__video_count
    def set_video_count(self, value):
        if value > 0:
            self._YouTubeChannel__video_count = value
        else:
            raise ValueError
        

#Testing getters and setters
def main():
        channel = YouTubeChannel("UVUCS1410", 150)
        print(channel)
        name = channel.get_name()
        print(name)
        video_count = channel.get_video_count()
        print(video_count)
        channel.set_name("YEET")
        name = channel.get_name()
        print(name)
        channel.set_video_count(1000000)
        video_count = channel.get_video_count()
        print(video_count)
        #print(channel.name) error you can't access this outside of the class
        #same with print(channel.video_count)
        print(channel._YouTubeChannel__video_count)

if __name__ == "__main__":
        main()


    
