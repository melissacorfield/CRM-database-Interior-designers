-- Interior Designer Database: test version schema (as applied to the Supabase project).
-- One row per studio, holding the same record the prototype uses, plus one profile row per studio.
create table public.studios (
  id text primary key,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
create table public.profiles (
  id text primary key references public.studios(id) on delete cascade,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.studios enable row level security;
alter table public.profiles enable row level security;

-- TEST VERSION ACCESS: the page's public key can read and update records, but not create or delete them.
-- Replace with sign-in based rules (Supabase Auth) before any real contact data is loaded.
grant select, update on public.studios, public.profiles to anon, authenticated;
create policy "test read studios" on public.studios for select to anon, authenticated using (true);
create policy "test update studios" on public.studios for update to anon, authenticated using (true) with check (true);
create policy "test read profiles" on public.profiles for select to anon, authenticated using (true);
create policy "test update profiles" on public.profiles for update to anon, authenticated using (true) with check (true);

-- Merge changed fields into a record in one step, as the page expects.
create or replace function public.patch_studio(p_id text, p_patch jsonb)
returns void language sql security invoker set search_path = public as $$
  update public.studios set data = data || p_patch, updated_at = now() where id = p_id;
$$;
create or replace function public.patch_profile(p_id text, p_patch jsonb)
returns void language sql security invoker set search_path = public as $$
  update public.profiles set data = data || p_patch, updated_at = now() where id = p_id;
$$;
grant execute on function public.patch_studio(text, jsonb) to anon, authenticated;
grant execute on function public.patch_profile(text, jsonb) to anon, authenticated;
