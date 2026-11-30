-- Shared demo is view-only: the public key can read but no longer change records.
-- To edit again, add Supabase sign-in and give signed-in users update rights instead of restoring anon access.
drop policy "test update studios" on public.studios;
drop policy "test update profiles" on public.profiles;
revoke update on public.studios, public.profiles from anon;
revoke execute on function public.patch_studio(text, jsonb) from anon;
revoke execute on function public.patch_profile(text, jsonb) from anon;
