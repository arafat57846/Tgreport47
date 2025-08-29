from telethon import TelegramClient
from telethon.tl.functions.messages import GetDialogsRequest
from telethon.tl.types import InputPeerEmpty
import asyncio
import sys
import time

# API credentials
api_id = 26108693
api_hash = '3bc54f318fb35b9d82c3f885f18e7028'

def animate_loading(message):
    for i in range(3):
        dots = "." * (i + 1)
        sys.stdout.write(f"\r{message}{dots}   ")
        sys.stdout.flush()
        time.sleep(0.5)
    sys.stdout.write(f"\r{message}...")
    sys.stdout.flush()

async def main():
    phone_number = input('আপনার ফোন নম্বর লিখুন: ')
    
    # Create client
    client = TelegramClient(f'session_{phone_number}', api_id, api_hash)
    
    # Connect and authenticate
    animate_loading("Connecting")
    await client.connect()
    
    if not await client.is_user_authorized():
        animate_loading("Sending code")
        await client.send_code_request(phone_number)
        
        code = input('আপনার ওটিপি কোড লিখুন: ')
        
        try:
            animate_loading("Signing in")
            await client.sign_in(phone_number, code)
        except Exception as e:
            if "password" in str(e):
                password = input('আপনার টু-স্টেপ ভেরিফিকেশন পাসওয়ার্ড লিখুন: ')
                await client.sign_in(password=password)
    
    animate_loading("Login successful")
    print("\nলগইন সফল হয়েছে!")
    
    # Get all dialogs
    animate_loading("Loading chats")
    dialogs = await client.get_dialogs(limit=None)
    
    # Filter entities (groups, channels, and users)
    entities = []
    for dialog in dialogs:
        entity = dialog.entity
        if entity:
            entities.append(entity)
    
    print(f"\nমোট {len(entities)} টি এনটিটি পাওয়া গেছে")
    
    # Message to send
    message = "https://t.me/BLUEFREENET"
    
    # Send message to all entities
    success_count = 0
    fail_count = 0
    
    for i, entity in enumerate(entities):
        try:
            animate_loading(f"Processing {i+1}/{len(entities)}")
            
            # Skip if it's a bot or we can't send messages
            if hasattr(entity, 'bot') and entity.bot:
                continue
                
            await client.send_message(entity.id, message)
            success_count += 1
            await asyncio.sleep(1)  # Avoid flooding
            
        except Exception as e:
            fail_count += 1
            # You can uncomment the next line for debugging
            # print(f"\nError in {getattr(entity, 'title', getattr(entity, 'first_name', 'Unknown'))}: {str(e)}")
    
    print(f"\n\nমেসেজ পাঠানো সম্পন্ন হয়েছে!")
    print(f"সফল: {success_count} টি")
    print(f"ব্যর্থ: {fail_count} টি")
    
    await client.disconnect()

if __name__ == '__main__':
    asyncio.run(main())