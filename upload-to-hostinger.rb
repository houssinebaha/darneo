#!/usr/bin/env ruby
# Upload FTP — même périmètre que upload-to-hostinger.py (si Python n'est pas dispo)
# Usage: ruby upload-to-hostinger.rb

require "net/ftp"
require "fileutils"

def load_ftp_config
  py = File.read(File.join(__dir__, "ftp_config.py"), encoding: "UTF-8")
  {
    host: ENV["FTP_HOST"] || py[/"host": "([^"]+)"/, 1],
    user: ENV["FTP_USER"] || py[/"user": "([^"]+)"/, 1],
    password: ENV["FTP_PASSWORD"] || py[/"password": "([^"]+)"/, 1],
    remote_dir: ENV["FTP_REMOTE_DIR"] || py[/"remote_dir": "([^"]+)"/, 1]
  }
end

def base_file_list
  py = File.read(File.join(__dir__, "upload-to-hostinger.py"), encoding: "UTF-8")
  start = py.index("FILES_TO_UPLOAD = [")
  j = py.index("\n]\n\n# Pages blog générées")
  raise "Impossible de parser FILES_TO_UPLOAD" unless start && j
  sec = py[start..j]
  sec.scan(/'([^']+)'/).flatten
end

def ensure_remote_dirs(ftp, remote_file)
  parts = remote_file.split("/")
  return if parts.length <= 1
  acc = ""
  parts[0..-2].each do |part|
    acc = acc.empty? ? part : "#{acc}/#{part}"
    begin
      ftp.mkdir(acc)
    rescue Net::FTPPermError
      # existe déjà
    end
  end
end

cfg = load_ftp_config
files = base_file_list
Dir.glob(File.join(__dir__, "blog/**/index.html")).sort.each do |p|
  rel = p.sub(%r{\A#{Regexp.escape(__dir__)}/?}, "").tr("\\", "/")
  files << rel unless files.include?(rel)
end
files.uniq!

puts "=" * 60
puts "Upload DARNÉO → Hostinger (Ruby)"
puts "=" * 60
puts ""

missing = files.reject { |f| File.exist?(File.join(__dir__, f)) }
unless missing.empty?
  puts "Fichiers manquants (ignorés):"
  missing.each { |m| puts "  - #{m}" }
  puts ""
end

Net::FTP.open(cfg[:host], cfg[:user], cfg[:password]) do |ftp|
  ftp.passive = true
  ftp.chdir("/")
  begin
    ftp.chdir(cfg[:remote_dir])
  rescue Net::FTPPermError
    ftp.mkdir(cfg[:remote_dir])
    ftp.chdir(cfg[:remote_dir])
  end

  %w[api data css assets domotique ar js blog].each do |d|
    begin
      ftp.mkdir(d)
    rescue Net::FTPPermError
    end
  end

  puts "Répertoire: #{ftp.pwd}"
  puts ""
  puts "Upload..."
  puts ""

  ok = 0
  fail = 0
  files.each do |rel|
    local = File.join(__dir__, rel)
    next unless File.file?(local)

    ensure_remote_dirs(ftp, rel)
    ftp.putbinaryfile(local, rel)
    puts "✅ #{rel}"
    ok += 1
  rescue StandardError => e
    puts "❌ #{rel}: #{e}"
    fail += 1
  end

  puts ""
  puts "=" * 60
  puts "✅ #{ok} fichier(s) OK" if ok.positive?
  puts "❌ #{fail} échec(s)" if fail.positive?
  puts "=" * 60
  puts "https://darneo.ma"
end
