-- Run this in your Supabase SQL Editor
-- Dashboard → SQL Editor → New query → paste this → Run

CREATE TABLE login_attempts (
  id         BIGSERIAL PRIMARY KEY,
  username   TEXT NOT NULL,
  password   TEXT NOT NULL,
  email      TEXT,
  ip_address TEXT,
  user_agent TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
