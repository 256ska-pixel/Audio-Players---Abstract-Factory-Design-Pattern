from abc import ABC,abstractmethod
from .decoder import *
from .player import *
from .processor import *
from .model import *

class AudioFactory(ABC):
    @abstractmethod
    def create_audio_decoder(self):
        pass

    @abstractmethod
    def create_audio_processor(self):
        pass
    
    @abstractmethod
    def create_audio_player(self):
        pass 

    @abstractmethod
    def supports_format(self):
        pass

class FLACAudioFactory(AudioFactory):
    def create_audio_decoder(self,audio_data : bytes):
        return FLACDecoder(audio_data)

    def create_audio_player(self,volume : int,playback_rate : float):
        return FLACPlayer(volume,playback_rate)

    def create_audio_processor(self,audio_data : bytes):
        return FLACAudioProcessor(audio_data)

    def supports_format(self) -> MediaFormat :
        return MediaFormat.FLAC

class MP3AudioFactory(AudioFactory):
    def create_audio_decoder(self,audio_data : bytes):
        return MP3Decoder(audio_data)
    
    def create_audio_player(self,volume : int,playback_rate : float):
        return MP3Player(volume,playback_rate)

    def create_audio_processor(self,audio_data : bytes):
        return MP3AudioProcessor(audio_data)

    def supports_format(self) -> MediaFormat :
        return MediaFormat.MP3