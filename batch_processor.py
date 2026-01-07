from job_bot import JobApplicationBot
import json
import time

class BatchJobProcessor:
    def __init__(self):
        self.bot = JobApplicationBot()
        self.results = []
    
    def load_job_urls(self, file_path):
        try:
            with open(file_path, 'r') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print("Job URLs file not found. Creating sample file...")
            sample_urls = [
                "https://example-company1.com/careers/apply",
                "https://example-company2.com/jobs/apply/123"
            ]
            with open(file_path, 'w') as f:
                f.write('\n'.join(sample_urls))
            return sample_urls
    
    def process_applications(self, urls_file="job_urls.txt", delay=30):
        urls = self.load_job_urls(urls_file)
        
        for i, url in enumerate(urls):
            print(f"\nProcessing {i+1}/{len(urls)}: {url}")
            
            try:
                self.bot.apply_to_job(url)
                self.results.append({"url": url, "status": "completed"})
            except Exception as e:
                print(f"Failed: {e}")
                self.results.append({"url": url, "status": "failed", "error": str(e)})
            
            if i < len(urls) - 1:
                print(f"Waiting {delay} seconds before next application...")
                time.sleep(delay)
        
        self.save_results()
    
    def save_results(self):
        with open('application_results.json', 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResults saved. Completed: {len([r for r in self.results if r['status'] == 'completed'])}")

if __name__ == "__main__":
    processor = BatchJobProcessor()
    processor.process_applications()