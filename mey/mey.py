import streamlit as st

# めいちゃんのデータ（ここを自分のリストに変えてね！）
mei_songs = [
	("king", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=407"),
	("メビウス", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=682"),
	("猫", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=1144"),
	("かもめが飛んだ日", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=1369"),
	("mela", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=1665"),
	("フィクサー", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=1872"),
	("ブライトサイン", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=2230"),
	("花束", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=2539"),
	("ジャンキーナイトタウンオーケストラ", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=2998"),
	("長く短い祭り", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=3360"),
	("白日", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=3755"),
	("絶え間なく藍色", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=4170"),
	("夜もすがら君想ふ", "https://www.youtube.com/live/ZcPyNXCgztY?si=mk35ozGWlCRi9RN-&t=4510"),
	("アンパンマンのマーチ", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=6m10s"),
	("コールボーイ", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=10m"),
	("金曜日のおはよう", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=15m29s"),
	("うっせぇわ", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=20m48s"),
	("ドラマツルギー", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=26m40s"),
	("メビウス", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=32m50s"),
	("虎視眈々", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=38m30s"),
	("白い恋人たち", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=45m28s"),
	("白い雪のプリンセスは", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=52m33s"),
	("All I want for christmas is you", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=57m44s"),
	("lemon", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=1h01m45s"),
	("シニカルブルーは眠らない", "https://www.youtube.com/live/kwR5FmR9Eak?si=zs6ARThx7W36rRGS&t=1h08m49s"),
	("エンヴィキャットウォーク", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=9m15s"),
	("ブリキノダンス", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=14m27s"),
	("ヴィラン", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=19m15s"),
	("vinyl", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=24m20s"),
	("シニカルナイトプラン", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=27m27s"),
	("バレリーコ", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=32m15s"),
	("secret Answer", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=38m59s"),
	("アスノヨゾラ哨戒班", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=44m48s"),
	("歌舞伎町の女王", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=50m45s"),
	("本能", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=54m08s"),
	("pretender", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=59m17s"),
	("Teenager Forever", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=1h06m26s"),
	("ライムライト", "https://www.youtube.com/live/AzSD-UYnXjk?si=bM7Vh433-7T9lmaC&t=1h12m21s"),
	("ブリキノダンス", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=12m09s"),
	("テレキャスタービーボーイ", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=17m11s"),
	("king", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=21m09s"),
	("メーベル", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=25m47s"),
	("シャルル", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=31m12s"),
	("ヴィラン", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=38m17s"),
	("オートファジー", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=45m37s"),
	("白日", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=51m02s"),
	("夜桜", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=59m02s"),
	("ロキ", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=1h04m00s"),
	("Alice in N.Y.", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=1h10m49s"),
	("夜に駆ける", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=1h18m20s"),
	("メビウス", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=1h23m44s"),
	("ライムライト", "https://www.youtube.com/live/UCLnHoySeSw?si=A050M6hNclu0-vEM&t=1h29m09s"),
	("Blessing", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("千本桜", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("リバーシブルキャンペーン", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("マトリョシカ", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("ボッカデラベリタ", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("ナンセンス文学", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("テレキャスタービーボーイ", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("紅蓮華", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("丸の内サディスティック", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("夕立のりぼん", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),
	("ジャガーノート", "https://www.youtube.com/live/0ZhBAdUNfag?si=Q46PYR98m5ZyGtGu"),

]

st.title("🍊 めいちゃん歌枠検索 🍊")
query = st.text_input("曲名を入れてね")

if st.button("検索"):
	if query:
		results = [s for s in mei_songs if query in s[0]]
		
		if not results:
			st.error("見つからなかったよ…😢")
		else:
			st.success(f"{len(results)}件見つけたよ！✨")
			for name, url in results:
				st.write(f"🎤・**{name}**")
				st.markdown(f"[YouTubeで再生]({url})")
				st.write("---")