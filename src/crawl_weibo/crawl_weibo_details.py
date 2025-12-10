import requests
from lxml import etree
import json
import pandas as pd
import csv


def get_info(d):
    headers = {
        "Referer": "https://m.weibo.cn/p/index?containerid=10080869d6beffab0807555951e7f947224de3&luicode=10000011&lfid=100103type%3D92%26q%3D%E5%90%8C%E5%9F%8E%26t%3D",
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
        "sec-ch-ua": "\"Not_A Brand\";v=\"8\", \"Chromium\";v=\"120\", \"Google Chrome\";v=\"120\"",
        "sec-ch-ua-mobile": "?1",
        "sec-ch-ua-platform": "\"Android\""
    }
    url = f"https://m.weibo.cn/status/{d[-1]}"
    response = requests.get(url, headers=headers)
    html=etree.HTML(response.text)
    s_list=html.xpath('//script/text()')
    for s in s_list:
        if '$render_data =' in s:
            r=json.loads(s.split('$render_data = [')[-1].split('][')[0])
            text=r['status']['text']
            h=etree.HTML(text)
            t_list=h.xpath('//text()')
            content=''.join(t for t in t_list if t!='杭州')
            nick=r['status']['user']['screen_name']
            reposts_count=r['status']['reposts_count']
            attitudes_count=r['status']['attitudes_count']
            comments_count=r['status']['comments_count']
            print(nick,d[1],content,reposts_count,attitudes_count,comments_count)
            with open('weibo_raw_hk.csv', 'a', newline='', encoding='utf-8-sig') as f:
                w = csv.writer(f)
                w.writerow([nick,d[1],content,reposts_count,attitudes_count,comments_count])


if __name__=='__main__':
    df=pd.read_csv('weibo_raw_hk.csv',header=None)
    df=df.drop_duplicates()
    data=df.values.tolist()
    i=0
    for d in data[i:]:
        i+=1
        try:
            print(i,len(data))
            get_info(d)
        except:
            pass


import pandas as pd

df=pd.read_csv('weibo_raw_hk.csv',header=None)
df.columns=['user','time','text','share','like','comment']
df.to_excel('weibo_raw_hk.csv',index=False)