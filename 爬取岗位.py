#出现json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)改cookie
import re
import requests
import json
import urllib3

urllib3.disable_warnings()

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) '
                         'Chrome/92.0.4515.131 Safari/537.36 SLBrowser/8.0.0.2242 SLBChan/11',
            'Cookie': '_uab_collina=166942234995517577834974; acw_tc=ac11000116694223483594322e00e1c631c405533577d79dbff78bc97a5e41; guid=802c9b9435beb0e468182ee341cce041; nsearch=jobarea%3D%26%7C%26ord_field%3D%26%7C%26recentSearch0%3D%26%7C%26recentSearch1%3D%26%7C%26recentSearch2%3D%26%7C%26recentSearch3%3D%26%7C%26recentSearch4%3D%26%7C%26collapse_expansion%3D; search=jobarea%7E%60000000%7C%21ord_field%7E%600%7C%21recentSearch0%7E%60000000%A1%FB%A1%FA000000%A1%FB%A1%FA0000%A1%FB%A1%FA00%A1%FB%A1%FA99%A1%FB%A1%FA%A1%FB%A1%FA99%A1%FB%A1%FA99%A1%FB%A1%FA99%A1%FB%A1%FA99%A1%FB%A1%FA9%A1%FB%A1%FA99%A1%FB%A1%FA%A1%FB%A1%FA0%A1%FB%A1%FA%CA%FD%BE%DD%BF%E2%A1%FB%A1%FA2%A1%FB%A1%FA1%7C%21; sajssdk_2015_cross_new_user=1; partner=51jobhtml5; acw_sc__v3=63815f1079332ca5d2554eec026bc432fc2d467f; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%22802c9b9435beb0e468182ee341cce041%22%2C%22first_id%22%3A%22184b1537cf8d02-09eea703b8ec8b8-7d5d5471-1024000-184b1537cf9be3%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTg0YjE1MzdjZjhkMDItMDllZWE3MDNiOGVjOGI4LTdkNWQ1NDcxLTEwMjQwMDAtMTg0YjE1MzdjZjliZTMiLCIkaWRlbnRpdHlfbG9naW5faWQiOiI4MDJjOWI5NDM1YmViMGU0NjgxODJlZTM0MWNjZTA0MSJ9%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%24identity_login_id%22%2C%22value%22%3A%22802c9b9435beb0e468182ee341cce041%22%7D%2C%22%24device_id%22%3A%22184b1537cf8d02-09eea703b8ec8b8-7d5d5471-1024000-184b1537cf9be3%22%7D; ssxmod_itna=QqfxgDyD0DB7j4BPGKiQ230IjO4m2wok8CY4xxqGX3+YDZDiqAPGhDC38z43RT2qhKYWonWpi3WxrOIKfRBipboz+DB3DEx06xFrKxiiyDCeDIDWeDiDGb7D=xGYDjAKzCcDm4i7DYqiODl9FjxDaXxi3frKDR65D0PTFDQKDuEFCO2BsT4D1qeHPaAKD9aoDsr0E3A9wAff4cP5A++A3mP7GDCKDjZv8DmnFT4Gd615+/Qh3zQrea2iee0RDaB0e3Q0YrQGH5QG4TGGdzQDqqGG56C2PbntDihGusoD; ssxmod_itna2=QqfxgDyD0DB7j4BPGKiQ230IjO4m2wok8CY4xxA6nhoKD/iIWDFOA809ZPAP=e8/Iiu4QNglOqFPKxZiqnLNxoiwG+HeDIeydNcfgh0L3aqNBaK8cfQoZ888zuKrQBafvw1KXyu5Qv3W0qRfYAR+kj3Q0EI0wj6KBE5Pj2BBL3zl0igzRvDLuTcznTioM0dMkNEUuDM4W2DEwQ9CeudwLUuR65G4hHszRwrLMTABCQzDRr1wq7qLx=9bQ=cKDxczYOqcQtybR5GmLk=LSrzK+vLxUocPvNz7W1KOf5CDnCBLWTIMEZPxFIUyBlnMzr=Bhg3KyKRgBF/t7i87uiHfiBewYNS54E5siBKNnjD5ZAA6jHiey4qRAn5a+qQD52ShvGYgWBoLYxp7fDymGx4vWdOwnicDbxDKL=tBPqAKQGDKRq10kdZKnBErcDagED7=DYI4eD=='
           }
for page in range(1,2):
    url = 'https://search.51job.com/list/000000,000000,0000,00,9,99,%25E6%2595%25B0%25E6%258D%25AE%25E5%25BA%2593,2,{}.html?lang=c&postchannel=0000&workyear=99&cotype=99&degreefrom=99&jobterm=99&companysize=99&ord_field=0&dibiaoid=0&line=&welfare='.format(page)
    resp=requests.get(url,headers=headers,verify=False).text     #还有Verify，爬取网页数据时，如果在Pycharm控制台出现了关于json红色警报，那可能是网站缺少数字证书，添加代码verify=False就好了。
    # 分析
    r = re.findall('window.__SEARCH_RESULT__ = (.*?)</script>',resp,re.S)
    print(r)
    string = ''.join(r) #就是将传入的字符串数组(必须是字符串string) value，用特定的分隔符 separator 进行分割
    # print(string)
    #json 提取字典
    infodict = json.loads(string)   #将str类型的数据转换为dict类型
    # print(infodict)
    engine_jds = infodict['engine_jds']   #lie
    for i in engine_jds:
        # print(i)
        job_name = i['job_name']  #岗位名
        # print(job_name)
        company_name = i['company_name']    #公司名
        # print(company_name)
        providesalary_text= i['providesalary_text']   #薪资
        # print(providesalary_text)
        workarea_text = i['workarea_text']              #工作地点
        # print(workarea_text)
        companytype_text = i['companytype_text']        #公司类型
        # print(companytype_text)
        companysize_text = i['companysize_text']  #公司规模
        # print(companysize_text)
        companyind_text =i['companyind_text']   #行业
        # print(companyind_text)
        jobwelf = i['jobwelf']              #公司描述
        # print(jobwelf)
        # attribute_text = i['attribute_text'][2]
        # print(attribute_text)


        #保存
        with open('11.26.csv','a')as f:
            f.write('{},{},{},{},{},{},{},{}\n'.format(job_name,company_name,providesalary_text,workarea_text,companytype_text,
                                                       companysize_text,companyind_text,jobwelf))