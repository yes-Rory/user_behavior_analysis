import pandas as pd

user_event = pd.DataFrame({
    "user_id":[1001,1002,1002,1002,1003,1003,
               1004,1004,1004,1004,1004,1005,1005,
             1006,1006,1006,1007,1007,1008,1008,1008,1008,
             1009,1010,1010,1011,1011,1011,1011,
             1012,1012,1012,1013,1013,1013,
             1014,1014,1014,1014],
    "event":["Home","Search","Detail","Cart","Favorite","Payment",
             "Home","Search","Detail","Cart","Payment","Recommend","Payment",
             "Live","Detail","Payment","Home","Search","Home","Search","Detail","Cart",
             "Recommend","Share","Coupon","Customer Service","Detail","Cart","Payment",
             "Home","Detail","Exit","Live","Detail","Payment",
             "Search","Detail","Cart","Payment"],
    "event_time":["9:00","8:00","9:00","10:00","15:00","18:00",
                  "9:00","9:30","10:00","11:00","11:10","9:00","9:10",
                  "18:00","18:30","19:00","11:00","11:10","20:00","20:10","20:30","21:00",
                  "9:00","9:30","10:00","11:00","11:10","13:00","13:10",
                  "18:00","18:30","19:00","19:00","20:10","20:30",
                  "17:00","17:30","19:00","20:00"],
    "product_id":[101,102,102,102,103,103,
                  104,104,104,104,104,105,105,
                  106,106,106,107,107,108,108,108,108,
                  109,110,110,111,111,111,111,
             112,112,112,113,113,113,
             114,114,114,114]
})
# print(user_event)

# step 1：数据清洗
user_event["event_time"]=pd.to_datetime(user_event["event_time"],format="%H:%M")
# step 2: 按照user_id和event_time排序
user_event=user_event.sort_values(["user_id","event_time"])

# 业务1：路径分析
# 成功用户路径
# step 1：筛选出支付成功的用户
success_user=user_event[
    user_event["event"]=="Payment"]["user_id"].unique()
# print(success_user)
# step 2：取出支付成功用户的所有行为
success_path=user_event[
    user_event["user_id"].isin(success_user)]
# step 3：构建成功用户的完整访问路径
path = success_path.groupby("user_id")["event"].agg("->".join)
# print(path)
# step 3：进一步统计访问路径数
count_path=path.value_counts()
print(count_path)
# 增加对比分析：失败用户路径
total_path = user_event.groupby("user_id")["event"].agg("->".join)
# print(total_path)
# Top路径
count_total_path=total_path.value_counts()
print(count_total_path)

# 业务2：用户入口分析
# step 1:入口识别
entry_point=user_event.groupby("user_id").first()["event"]
# print(entry_point)
# step 2:统计各入口用户数
total_entry=entry_point.value_counts()
print(total_entry)

# 业务3：入口转化率
# step 1:统计成功入口数
success_entry=success_path.groupby("user_id").first()["event"]
total_success_entry=success_entry.value_counts()
print(total_success_entry)
# step 2:计算成功入口转化率
entry_conversion=(total_success_entry/total_entry*100).fillna(0)
print(entry_conversion)

# result = (
#     views.loc[views["author_id"] == views["viewer_id"], "author_id"]
#     .drop_duplicates()
#     .sort_values()
#     .to_frame("id")
# )
# result= views.groupby("author_id")["viewer_id"].size().reset_index(name="cnt")
# result=result[ result["cnt"]>1]
# # select author_id
# # from views
# # where author_id = viewer_id
# # group by author_id
# # having count(*)>2
# result = (
#     views[views["author_id"]==views["viewer_id"]]
#     .groupby("author_id")
#     .size()
#     .reset_index(name="cnt")
# )
# result = result[ result["cnt"]>2 ]