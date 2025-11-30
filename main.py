from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import platform

Window.clearcolor = (0.05, 0.05, 0.08, 1)
ANDROID = (platform == 'android')

class RadioSimbaApp(App):
    def build(self):
        self.title = "Radio Simba"
        self.playing = False
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        layout.add_widget(Label(
            text='[b]RADIO SIMBA[/b]\nFfe Mmwe',
            markup=True, size_hint_y=0.15, font_size='20sp'
        ))
        
        self.status = Label(text='Ready', size_hint_y=0.1, font_size='16sp')
        layout.add_widget(self.status)
        
        self.play_btn = Button(
            text='▶ PLAY LIVE',
            size_hint_y=0.15, font_size='24sp',
            background_color=(0.12, 0.60, 0.95, 1)
        )
        self.play_btn.bind(on_press=self.toggle)
        layout.add_widget(self.play_btn)
        
        scroll = ScrollView(size_hint_y=0.5)
        info = BoxLayout(orientation='vertical', size_hint_y=None, padding=10, spacing=5)
        info.bind(minimum_height=info.setter('height'))
        
        info.add_widget(Label(text='[b]OUR SHOWS[/b]', markup=True, size_hint_y=None, height=40, font_size='18sp'))
        
        for show in [
            "🎙️ SIMBA TAXI - Connie Nalugwa (6-10 AM)",
            "🎙️ Emambya Esaze - Kakos (4-6 AM)",
            "🎙️ Binsangawano - Julius Bbosa (6-10 AM)",
            "🎙️ Tokammalirawo - Sureman Segawa (5-8 PM)",
        ]:
            info.add_widget(Label(text=show, size_hint_y=None, height=35, font_size='14sp'))
        
        scroll.add_widget(info)
        layout.add_widget(scroll)
        
        layout.add_widget(Label(
            text='📞 +256 772 512826\n🌐 radiosimba.ug',
            size_hint_y=0.1, font_size='12sp'
        ))
        
        return layout
    
    def toggle(self, instance):
        if not self.playing:
            self.start_stream()
        else:
            self.stop_stream()
    
    def start_stream(self):
        if not ANDROID:
            self.status.text = 'Android only'
            return
        
        try:
            from jnius import autoclass
            MediaPlayer = autoclass('android.media.MediaPlayer')
            AudioManager = autoclass('android.media.AudioManager')
            
            self.player = MediaPlayer()
            self.player.setAudioStreamType(AudioManager.STREAM_MUSIC)
            self.player.setDataSource('https://www.radiosimba.ug/stream')
            
            def on_prepared(mp):
                mp.start()
                self.playing = True
                self.play_btn.text = '■ STOP'
                self.play_btn.background_color = (1.0, 0.2, 0.2, 1)
                self.status.text = '🔴 LIVE'
            
            def on_error(mp, what, extra):
                self.playing = False
                self.status.text = 'Error'
                self.play_btn.text = '▶ PLAY LIVE'
                self.play_btn.background_color = (0.12, 0.60, 0.95, 1)
                return True
            
            self.player.setOnPreparedListener(on_prepared)
            self.player.setOnErrorListener(on_error)
            self.player.prepareAsync()
            self.status.text = 'Connecting...'
        except Exception as e:
            self.status.text = 'Error: {}'.format(str(e)[:20])
    
    def stop_stream(self):
        try:
            if hasattr(self, 'player'):
                self.player.stop()
                self.player.release()
        except:
            pass
        self.playing = False
        self.play_btn.text = '▶ PLAY LIVE'
        self.play_btn.background_color = (0.12, 0.60, 0.95, 1)
        self.status.text = 'Stopped'

if __name__ == '__main__':
    RadioSimbaApp().run()