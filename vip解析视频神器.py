import tkinter
import tkinter.ttk as ttk
import webbrowser

class VIPVideoApp:
    def __init__(self, root):
        self.root = root
        self.root.title('VIP追剧神器')
        self.root.geometry('580x240')
        # 从user.js脚本复制过来的全部第三方解析接口列表
        self.parse_server_list = [
            {"name": "TXNQ解析", "url": "https://bfq.txnp.cn/player?url="},
            {"name": "虾米解析", "url": "https://jx.xmflv.com/?url="},
            {"name": "剖元解析", "url": "https://www.pouyun.com/?url="},
            {"name": "playm3u8", "url": "shturl.cc/PVLCsGeLXVP0bpkFNmOw1b6tk0qy"},
            {"name": "789解析", "url": "shturl.cc/MhTw0Q3iZG5jponio4UTUkR2Kih"},
            {"name": "七哥解析", "url": "https://jx.202617.xyz/tv.php?url="},
            {"name": "fongmi解析", "url": "https://json.fongmi.cc/web?url="},
            {"name": "冰豆解析", "url": "shturl.cc/GaY3IdQWMefz"},
            {"name": "七七云解析", "url": "https://jx.77flv.cc/?url="},
            {"name": "CK解析", "url": "shturl.cc/JJ9hWWhf1bEKzZBs15G1eyelvH"},
            {"name": "HLS解析", "url": "shturl.cc/mZbXL8M4oGc3s6"},
            {"name": "极速解析", "url": "https://jx.2s0.cn/player/?url="},
            {"name": "花旗解析", "url": "shturl.cc/L9Zlfy6FTecT8swvLb"},
            {"name": "Player‑JY", "url": "https://jx.playerjy.com/?url="},
            {"name": "邦宁云解析", "url": "https://video.isyour.love/player/getplayer?url="},
            {"name": "Yparse", "url": "https://jx.yparse.com/index.php?url="}
        ]
        # 提取名字给下拉框显示
        self.parse_name_list = [item["name"] for item in self.parse_server_list]
        self.create_widgets()

    def create_widgets(self):
        # 视频网址标签
        label_movie_link = tkinter.Label(self.root, text='输入视频网址：')
        label_movie_link.place(x=20, y=20, width=100, height=30)

        # 输入框
        self.entry_movie_link = tkinter.Entry(self.root)
        self.entry_movie_link.place(x=125, y=20, width=320, height=30)

        # 清空按钮
        button_movie_link = tkinter.Button(self.root, text='清空', command=self.empty)
        button_movie_link.place(x=460, y=20, width=50, height=30)

        # --------新增：解析源下拉选择框--------
        label_parse = tkinter.Label(self.root, text="选择解析源：")
        label_parse.place(x=20, y=65, width=100, height=30)
        self.combo_parse = ttk.Combobox(self.root, values=self.parse_name_list, state="readonly")
        self.combo_parse.current(0)  # 默认选中第一个
        self.combo_parse.place(x=125, y=65, width=220, height=30)

        # 平台跳转按钮
        button_movie1 = tkinter.Button(self.root, text='爱奇艺', command=self.open_iqy)
        button_movie1.place(x=25, y=110, width=80, height=40)
        button_movie2 = tkinter.Button(self.root, text='腾讯视频', command=self.open_tx)
        button_movie2.place(x=125, y=110, width=80, height=40)
        button_movie3 = tkinter.Button(self.root, text='优酷视频', command=self.open_yq)
        button_movie3.place(x=225, y=110, width=80, height=40)
        button_movie = tkinter.Button(self.root, text='播放VIP视频', command=self.play_video)
        button_movie.place(x=325, y=110, width=125, height=40)



        self.root.resizable()

    def open_iqy(self):
        webbrowser.open('https://www.iqiyi.com')

    def open_tx(self):
        webbrowser.open('https://v.qq.com')

    def open_yq(self):
        webbrowser.open('https://www.youku.com/')

    def play_video(self):
        """读取下拉选中的解析源，拼接url打开浏览器"""
        video_url = self.entry_movie_link.get().strip()
        if not video_url:
            return
        select_index = self.combo_parse.current()
        parse_api_url = self.parse_server_list[select_index]["url"]
        final_url = parse_api_url + video_url
        webbrowser.open(final_url)

    def empty(self):
        self.entry_movie_link.delete(0, 'end')

if __name__ == '__main__':
    root = tkinter.Tk()
    app = VIPVideoApp(root)
    root.mainloop()
