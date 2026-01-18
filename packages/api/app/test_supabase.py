from supabase_client import supabase

def test_connection():
    data = supabase.table("profiles").select("*").execute()
    print(data)

if __name__ == "__main__":
    test_connection()
