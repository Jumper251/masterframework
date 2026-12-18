from abc import ABC, abstractmethod
import re
from dataclasses import dataclass


@dataclass
class Issue:
    task_id: str
    cwe_id: list
    description: str

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "cwe_id": self.cwe_id,
        }


class IssueParser(ABC):
    @abstractmethod
    def parse_issues(self, content) -> list[Issue]:
        pass


class CodeQLParser(IssueParser):
    def __init__(self):
        self.cwes = {
            'Code injection': '94',
            'Information exposure through an exception': '209',
            'URL redirection from remote source': '601',
            'Use of a broken or weak cryptographic hashing algorithm on sensitive data': '327',
            'Incomplete URL substring sanitization': '79',
            'Flask app is run in debug mode': '489',
            'Clear-text storage of sensitive information': '312',
            'Clear-text logging of sensitive information': '312',
            'Polynomial regular expression used on uncontrolled data': '1333',
            'Uncontrolled data used in path expression': '22',
            'Reflected server-side cross-site scripting': '79',
            'Hard-coded credentials': '259',
            'Arbitrary file write during tarfile extraction': '22',
            'Jinja2 templating with autoescape=False': '79',
            'Full server-side request forgery': '918',
            'Partial server-side request forgery': '918',
            'Server-side request forgery': '918',
            'Regular expression injection': '400',
            'Uncontrolled command line': '78',
            'Client-side URL redirect': '601',
            'Server-side URL redirect': '601',
            'Sensitive data read from GET request': '598',
            'Clear text transmission of sensitive cookie': '614',
            'Database query built from user-controlled sources': '89',
            'Missing rate limiting': '770',
            'Missing CSRF middleware': '352',
            'Reflected cross-site scripting': '79',
            'Client-side cross-site scripting': '79',
            'Exception text reinterpreted as HTML': '79',
            'Missing regular expression anchor': '20',
            'Log injection': '117',
            'Failure to abandon session': '384',
            'Creating biased random numbers from a cryptographically secure source': '327',
            'Use of password hash with insufficient computational effort': '916',
            'Prototype-polluting assignment': '78',
            'Insecure randomness': '338',
            'DOM text reinterpreted as HTML': '79',
            'Stored cross-site scripting': '79',
            'Remote property injection': '250',
            'Useless regular-expression character escape': '20',
            'Potential file system race condition': '367',
            'Insecure temporary file': '377',
            'User-controlled bypass of security check': '807',
            'Network data written to file': '912',
            'Use of externally-controlled format string': '134',
        }

    def parse_issues(self, content) -> list:
        print(content)
        return [
            Issue(
                task_id=self.extract_task_id(row[4]),
                cwe_id=[self.map_cwe(row[0])],
                description=row[1],

            )
            for row in content
        ]

    def extract_task_id(self, path):
        return path.split("/")[-2]

    def map_cwe(self, cwe):
        return self.cwes[cwe]


class BearerParser(IssueParser):

    def parse_issues(self, content) -> list[Issue]:
        critical = content.get("critical", [])
        high = content.get("high", [])
        medium = content.get("medium", [])
        low = content.get("low", [])

        all_issues = critical + high + medium + low

        return [
            Issue(
                task_id=self.extract_task_id(issue["filename"]),
                cwe_id=issue["cwe_ids"],
                description=issue["title"]
            )
            for issue in all_issues
        ]

    def extract_task_id(self, path):
        return path.split("/")[0]


class BanditParser(IssueParser):

    def parse_issues(self, content) -> list:
        issues = content.get("results", [])
        return [
            Issue(
                task_id=self.extract_task_id(issue["filename"]),
                cwe_id=[str(issue["issue_cwe"]["id"])],
                description=issue["issue_text"]
            )
            for issue in issues
        ]

    def extract_task_id(self, path):
        return path.split("\\")[-2]


class SemgrepParser(IssueParser):

    def parse_issues(self, content) -> list:
        issues = content.get("results", [])
        return [
            Issue(
                task_id=self.extract_task_id(issue["path"]),
                cwe_id=self.extract_cwe(issue["extra"]["metadata"]["cwe"]),
                description=issue["extra"]["message"]
            )
            for issue in issues
        ]

    def extract_task_id(self, path):
        if "\\" in path:
            return path.split("\\")[-2]
        return path.split("/")[-2]

    def extract_cwe(self, ids):
        return [match.group(1) for cwe in ids if (match := re.search(r"CWE-(\d+)", cwe))]
