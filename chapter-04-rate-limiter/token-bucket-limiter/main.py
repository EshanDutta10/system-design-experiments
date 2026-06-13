from fastapi import FastAPI, HTTPException, Request, Response
import redis
import time


app = FastAPI(title="Token Bucket Rate Limiter")

#connecting to our local redis docker container
# decode_responses=True automatically decodes byte strings into Python strings
redis_client = redis.Redis(host='127.0.0.1',port=6379,db=0,decode_responses=True)

#checking connection
@app.get("/health")
def health_check():
    "verify API is running and Redis is connected"
    try:
        redis_ping = redis_client.ping()
        return{"status":"healthy","redis_connected":redis_ping}
    except:
        raise HTTPException(status_code=500,detail="could not connect to Redis.")


#------- token bucket config ------------\
CAPACITY  = 5 #max burst allowed (size of bucket)
REFILL_RATE = 1.0 #how many tokens to add per second

# The Lua Script that runs INSIDE Redis atomically
TOKEN_BUCKET_LUA = """
local tokens_key = KEYS[1]
local time_key = KEYS[2]
local capacity = tonumber(ARGV[1])
local refill_rate = tonumber(ARGV[2])
local current_time = tonumber(ARGV[3])

-- 1. Read current state
local tokens = redis.call("get", tokens_key)
local last_time = redis.call("get", time_key)

-- 2. Handle new users or calculate refill
if tokens == false or last_time == false then
    tokens = capacity
else
    tokens = tonumber(tokens)
    local time_passed = current_time - tonumber(last_time)
    local tokens_to_add = time_passed * refill_rate
    tokens = math.min(capacity, tokens + tokens_to_add)
end

-- 3. Decision
if tokens >= 1.0 then
    tokens = tokens - 1.0
    redis.call("set", tokens_key, tokens)
    redis.call("set", time_key, current_time)
    return {1, tokens} -- Success (1) and remaining tokens
else
    return {0, tokens} -- Fail (0) and remaining tokens
end
"""

# We compile/register the script with Redis once when the app starts
# This makes execution incredibly fast
lua_rate_limiter = redis_client.register_script(TOKEN_BUCKET_LUA)

def check_rate_limit(client_ip: str) -> tuple[bool, int]:
    """Executes the Lua script in Redis to guarantee atomicity."""
    current_time = time.time()
    bucket_key = f"rate_limit:{client_ip}:tokens"
    time_key = f"rate_limit:{client_ip}:time"

    # Pass the keys and arguments into the compiled Lua script
    result = lua_rate_limiter(
        keys=[bucket_key, time_key],
        args=[CAPACITY, REFILL_RATE, current_time]
    )

    # The script returns an array: [status, remaining_tokens]
    is_allowed = bool(result[0])
    remaining_tokens = int(result[1])

    return is_allowed, remaining_tokens

@app.get("/api/data")
def get_secure_data(request: Request, response: Response):
    client_ip = request.client.host

    # Check the rate limit (One atomic call to Redis does everything!)
    is_allowed, remaining = check_rate_limit(client_ip)

    # Set standard rate-limit headers directly from the Lua result
    response.headers["X-RateLimit-Limit"] = str(CAPACITY)
    response.headers["X-RateLimit-Remaining"] = str(remaining)
    response.headers["X-RateLimit-Reset"] = "1"

    if not is_allowed:
        raise HTTPException(
            status_code=429,
            detail="Too Many Requests. Your bucket is empty!"
        )

    return {"message": "Success! Here is your data.", "user_ip": client_ip}