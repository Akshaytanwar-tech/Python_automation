user_failure_log=[]

with open("server_access.log","r") as logs:
    for log in logs:
        log_array = log.split(' | ')
        user =  log_array[1].replace("USER:","").strip()
        status =  log_array[2].replace("STATUS:","").strip()
        if(status=="FAILED"):
            for fail_log in user_failure_log:
                print(fail_log)
                if(fail_log["user"] == user):
                    print("ak")
                    user_failure_log["count"] = user_failure_log["count"] + 1
                else:
                    user_failure_log.append({"user":user,"count":1})
            
       
print(user_failure_log)