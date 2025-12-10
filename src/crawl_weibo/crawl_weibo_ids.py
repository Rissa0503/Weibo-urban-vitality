import csv

import requests
import datetime

def get_info(mid):
    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    }
    params = {
        "containerid": "100808aa8f3faa64ff47b0ce9a76682bde924c_-_sort_time",
        "lcardid": "frompoi",
        "extparam": "frompoi",
        "luicode": "10000011",
        "lfid": "100103type=1&q=香港",
        "since_id": mid
    }
    url = "https://m.weibo.cn/api/container/getIndex"

    response = requests.get(url, headers=headers, params=params).json()['data']['cards'][0]['card_group']
    for rr in response:
        r=rr['mblog']
        nick=r['user']['screen_name']
        created_at=r['created_at']
        c_time = str(datetime.datetime.strptime(
            created_at, '%a %b %d %H:%M:%S %z %Y')).replace('+08:00','')
        mid=r['mid']
        with open('香港.csv','a',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f)
            w.writerow([nick,c_time,mid])
            print(nick,c_time,mid)
    get_info(mid)


if __name__=='__main__':
    mid='4989089824644317'
    get_info(mid)

